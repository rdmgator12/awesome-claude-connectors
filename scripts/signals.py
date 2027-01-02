#!/usr/bin/env python3
"""data/signals.json: what is known about an entry beyond its text. Feeds site-data/.

    python3 scripts/signals.py pages [--only NEW_SINCE] [--doh]   # fetch each listed page once, date the ones that name the product
    python3 scripts/signals.py facets --feed feed.json            # no_account, read_only and countries from the directory feed
    python3 scripts/signals.py --check                            # CI-safe: schema and ids only, no network
    python3 scripts/signals.py --selftest                         # prove the rules on planted cases

One row per entry id, holding only what is known:
    url         the address the page check read; the export ignores a date whose url is no longer the entry's
    checked     the last date that address answered and its title, site name or main heading named the product
    no_account  true when the catalog record says the connector works with no account or sign-in
    read_only   true when the record says it is read-only and no tool name writes
    countries   countries the entry's own description or name states, at most five
A missing field means "not stated", never "no". Every rule leans towards leaving a field out.

Fetched pages and catalog text are data. Nothing in them is followed beyond HTTP redirects. --doh resolves names
over HTTPS: use it only on a network you own, to tell a dead domain from a filtered one.
"""
import datetime
import html
import json
import re
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import feed_diff
from export_site_data import DATA, REPO, check_iso_date, entry_id

SIGNALS = REPO / "data" / "signals.json"
FIELDS = ("url", "checked", "no_account", "read_only", "countries")

# ---- page check -----------------------------------------------------------
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0 Safari/537.36"
GENERIC = set(
    """ai app apps mcp server connector connectors the for and by with from your data notes note design tools tool search api pro plus hub
    cloud studio labs lab online official assistant agent agents chat docs doc manager analytics platform software system systems service
    services business free smart open auto team teams work home find finder check checker tracker builder maker generator calculator planner
    guide help claude connect intelligence insights insight solutions solution group digital global world web site website page pages market
    markets marketing sales shop store health legal finance money travel real estate jobs job news email mail calendar tasks task files file
    code test live easy simple quick fast best good great super mini micro mega meta base core central direct first next link links list lists
    view views book books time date daily today local city house people life love play game games music video photo image images content
    social media brand brands price prices rate rates deal deals trade trading invest stock stocks crypto bank banking card cards loan loans
    plan plans project projects report reports review reviews score scores scan scanner monitor alert alerts status info index library kit
    box bot bots copilot desk works workspace suite stack flow flows sync space spaces pilot mate buddy genie wizard master expert coach
    tutor lite beta demo version""".split()
)
NOISE = {"mcp", "ai", "app", "apps", "server", "connector", "for", "claude", "the", "by", "beta", "official", "api", "io", "com"}


def fold(text):
    text = unicodedata.normalize("NFKD", text or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


def names_product(name, page):
    """True when a page's own title, site name or main heading carries the product's name."""
    words, joined = set(fold(page).split()), fold(page).replace(" ", "")
    for form in {name, re.sub(r"\s*[(\[][^)\]]*[)\]]", " ", name)}:
        tokens = fold(form).split()
        whole = "".join(tokens)
        if len(whole) >= 4 and whole in joined:
            return True
        core = [t for t in tokens if t not in NOISE]
        if len("".join(core)) >= 4 and "".join(core) in joined and not all(t in GENERIC for t in core):
            return True
        if any(len(t) >= 4 and not t.isdigit() and t not in GENERIC and (t in words or len(t) >= 6 and t in joined) for t in tokens):
            return True
    flat = re.sub(r"\s+", "", page).casefold()
    return any(part.casefold() in flat for part in re.findall(r"[^\x00-\x7f]{2,}", re.sub(r"\s+", "", name)))


def page_text(raw):
    """Title, site name, social title and first heading of an HTML page, as one string."""
    found = re.findall(r"<title[^>]*>(.*?)</title>", raw, re.I | re.S)[:1] + re.findall(r"<h1[^>]*>(.*?)</h1>", raw, re.I | re.S)[:1]
    for prop in ("og:site_name", "og:title", "application-name"):
        for pattern in (rf'<meta[^>]+(?:property|name)=["\']{prop}["\'][^>]*content=["\']([^"\']*)', rf'<meta[^>]+content=["\']([^"\']*)["\'][^>]*(?:property|name)=["\']{prop}["\']'):
            found += re.findall(pattern, raw, re.I | re.S)[:1]
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", f)) for f in found)


def fetch(url, doh):
    """(status, body) through curl, whose TLS handshake more sites accept than urllib's. One retry on HTTP/1.1."""
    for extra in ([], ["--http1.1"]):
        with tempfile.NamedTemporaryFile() as body:
            cmd = ["curl", "-sSL", "--max-redirs", "8", "--max-time", "25", "--connect-timeout", "12", "--compressed", "--max-filesize", "8000000",
                   "-A", UA, "-H", "Accept: text/html,*/*;q=0.8", "-H", "Accept-Language: en-US,en;q=0.9", "-o", body.name, "-w", "%{http_code}"]
            cmd += (["--doh-url", "https://cloudflare-dns.com/dns-query"] if doh else []) + extra + [url]
            done = subprocess.run(cmd, capture_output=True, text=True)
            if done.returncode == 0:
                return done.stdout, Path(body.name).read_bytes()[:600_000].decode("utf-8", "replace")
    return "000", ""


def pages(data, rows, today, doh, only):
    todo = [e for e in data["connectors"] if not only or (rows.get(entry_id(e["name"])) or {}).get("checked", "") < only]

    def one(e):
        code, raw = fetch(e["url"], doh)
        return e, code == "200" and names_product(e["name"], page_text(raw))

    with ThreadPoolExecutor(64) as pool:
        for n, (e, ok) in enumerate(pool.map(one, todo), 1):
            if ok:
                rows.setdefault(entry_id(e["name"]), {}).update(url=e["url"], checked=today)
            if n % 1000 == 0:
                print(f"  {n}/{len(todo)}", file=sys.stderr, flush=True)
    return len(todo)


# ---- facets ---------------------------------------------------------------
_ACCOUNT = r"(?:account|sign[- ]?in|sign[- ]?up|login|log[- ]?in|registration)"
NO_ACCOUNT = re.compile(rf"(?i)(?:^|[.:;,!(•–-]\s*|\band\s+|\bwith\s+|\bis\s+|\bfree,?\s+)(?:no {_ACCOUNT}|(?:needs?|requires?) no {_ACCOUNT})\b|\b(?:needs?|requires?) no {_ACCOUNT}\b|\b(?:doesn't|does not|don't|do not) need an? {_ACCOUNT}\b|\bno {_ACCOUNT}(?:,? (?:or|and) [a-z -]{{2,20}})? (?:is |are )?(?:needed|required|necessary)\b")
# any sign that some of it does need one
ACCOUNT_TOO = re.compile(
    r"(?i)without an? (?:account|sign|log)|with (?:an?|your|the|a free) [\w .'-]{0,30}account|(?:your|an existing|a free|a paid|a pro|their) [\w.'-]{0,25} ?account|(?<!no )account is (?!not )|account (?:tools|holders)|"
    r"\bsign(?:ed|s|ing)? in (?:to|with|once|for|adds)|\b(?:once|when|if|after) (?:you(?:'re| are)? )?(?:sign|log|connect)|\bsign in\b(?! (?:is|needed|required))|\blog in\b|oauth|(?<!no )(?<!or )(?<!nor )(?<!without )(?<!without an )(?<!without any )\bapi[- ]key(?! (?:is |are )?(?:needed|required|or|and))|"
    r"connect your|access (?:key|pass|token|code)s? |subscri(?:be|ber|ption) (?:is |required|plan|needed)|paid plan|pro plan|optional(?:ly)? (?:account|sign|log)|"
    rf"no {_ACCOUNT}[^.]{{0,40}}(?:needed|required|necessary) (?:only )?(?:for|to use) (?:the |its |our )?(?:current|previous|latest|free|basic|public|first|some|most|core|demo)\b|"
    rf"no {_ACCOUNT}[^.]{{0,40}}(?:needed|required|necessary) to (?:preview|browse|search|try|look|view|start|see|read|explore)\b|"
    r"(?:^|[.!?] )without (?:an?|your) (?:[\w'-]+ ){0,3}(?:key|token|plan|subscription)\b|"
    rf"(?:\b[\w-]+\.(?:com|io|ai|net|org|app|co|dev)|\b(?:web)?site) (?:is|needs|requires)\b[^.]{{0,40}}no {_ACCOUNT}"  # said of a website, not of the connector
)
# a tool that signs in or sells a plan outranks the prose
ACCOUNT_TOOL = re.compile(r"(?i)(?:^|[_.:/-])(?:log_?in|sign_?in|sign_?up|authenticate|(?:connect|link)_account|upgrade(?:_plan)?)$|(?:^|[_.:/-])(?:subscribe|upgrade)_(?:\w+_)?(?:pro|premium|plus|plan)$")
_RO = r"read[- ]only"
# the claim has to cover the whole connector: a bare mention may be about one tool, one mode or one plan
READ_ONLY = re.compile(
    rf"(?i)\b(?:connector|server|mcp|app|integration|service|connection|connecting|api|plugin|extension|access|it|claude|everything|both|they|\w+) (?:(?:is|are|stays?|remains?|works?) )(?:\w+,? ){{0,2}}?{_RO}\b"
    rf"|\b(?:a|an|this|strictly|fully|entirely|completely|purely|and|all|free,|public,|live,|account,|stateless,|needed,|key,) {_RO}\b"
    rf"|(?:^|[.!?:;,*•–—(-] ?){_RO}(?= ?(?:[.!,;:—–*)-]|$|and |by design|access|tools? (?:cover|that)|public|with no|data|view))"
    rf"|\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|\d+) (?:\w+,? )?{_RO} (?:\w+ )?tools\b"
)
READ_ONLY_PART = re.compile(
    rf"(?i)(?:choose|pick|select|either|option|default|switch|set)[^.]{{0,40}}{_RO}|{_RO} (?:or|by default|mode|scope|permission)|or {_RO}|optional sign[- ]?in"
    rf"|(?<!all )(?<!all the )(?<!all of the )(?<!its )\b(?:some|most|other|first|two|three|four|five|six|seven|eight|nine|ten|\d+) (?:\w+ ){{0,3}}(?:are|is) {_RO}"
    rf"|(?:stays?|keeps?) {_RO} (?:until|unless)|\ball \w+(?:, \w+)*,? and \w+ tools are {_RO}|\d+ (?:\w+ )?{_RO} (?:\w+ )?tools,? (?:plus|with|by default)\b"
    rf"|\b(?:most|many|some|mainly|mostly|nearly all|almost all)(?: of (?:them|these|the tools|its tools))? (?:\w+ )?(?:are )?{_RO}|\b(?:all other|all the other|everything else|the rest|the others?|other tools|otherwise|remaining)\b[^.]{{0,40}}{_RO}|{_RO},? (?:except|apart from|other than|unless)"
    rf"|{_RO} access|data {_RO}|{_RO} and (?!needs? no|requires? no|free|no |does not|doesn't|never|cannot|works without|public|idempotent|it )"
    rf"|\bnot {_RO}|{_RO} is the default|starts? {_RO}|investigate is {_RO}|\b(?:search|searching|lookup|inspection|direct data|data|listings?|calls|calculators|dashboards\b[^.]{{0,40}}) ?(?:tools )?(?:are|is) {_RO}|{_RO} (?:inspection|tools (?:return|never write|list)|here)\b|\w+ and \w+ \({_RO}\)"
    r"|(?<!no )(?<!without )(?<!any )(?<!or )\b(?:opt-in |safe |with )?write (?:tools?\b(?! is| are not)|access|mode)|\bread (?:and|&) (?:write|make changes)|allow full access|\b(?:if you )?(?:allow|let)s? (?:it |claude )?(?:to )?(?:make )?changes|(?:one|two|an) exceptions?\b"
    r"|pending (?:proposal|notary)|\bpropose (?:a |an )(?:text|change|correction|meeting)|records? a (?:proposal|fact|consultation)|\bcan (?:also )?(?:create a branch|block an ip|record a|leave a)|execute a change|\bacts in the\b|(?:fourth|fifth|last|separate) tool\b|publishing always|is saved to your|creates an unlisted|stores the (?:result|submitted)|monitor\w* un'azienda"
)
# read by hand on 2027-01-01 among 1,582 connectors with a tool name that is not plainly a read: these write, or their record does not settle it
NOT_READ_ONLY = frozenset(
    """aiffinity amoeba-ai api-mergn-com club-botguin condy consult-with-roy crebs-jobs-freelance-projects-and-salaries delivera demiton emma-ai-receptionist
    escale fire-suite growthos hgraph homotope ifc-india-import-duty-landed-cost legaion lojadigital lusor ma-ptite-paperasse manchester-tonight
    markdownregistry openpromoter pango planetgraph privatebrain-mcp qants-mizan reah repogates securenow seopop-seo-audit-rank-tracking sepay-mcp
    spocky tahoe-data-connector userb-crash-lab vasara vesta visure vonmetrics workatlas-mcp zycommerce""".split()
)
WRITES = re.compile(
    r"(?i)^(?:[a-z0-9]+[.:/]+)?(?:(?!(?:get|list|search|find|read|show|fetch|lookup|check|view|query|describe|explain|compare|count|browse|calculate|preview|summari[sz]e|latest|recent)[_-])[a-z0-9]{2,20}[_-])?(?:create|add|update|delete|send|edit|save|publish|schedule|book|cancel|remove|submit|post|approve|archive|upload|write|set|import|sync|start|stop|pause|resume|place|order|"
    r"pay|confirm|enable|disable|assign|move|reply|invite|share|register|run|execute|deploy|trigger|draft|record|log|mark|request|join|claim|apply|reserve|subscribe|unsubscribe|follow|like|report|propose|suggest|connect|manage|modify|change|rename|"
    r"restore|revoke|grant|merge|close|open|complete|generate|build|make|buy|sell|checkout|refund|track|watch|store|remember|forget|prepare|unwatch|unfollow|unsave|vote)(?:[_.-]|(?-i:[A-Z])|$)"
)
# names that put the verb last (contact_create, pages_write), unless a reading word comes before it (get_client_update)
WRITES_LAST = re.compile(
    r"(?i)^(?!.*(?:^|[_.:/-])(?:get|list|search|find|read|show|fetch|look|lookup|check|view|query|describe|explain|compare|count|browse|calculate|preview|plan|verify|identify|retrieve|how|can|where|who|quote|estimate)[_.-])"
    r".*[_.:/-](?:create|add|update|delete|send|edit|save|publish|cancel|remove|replace|submit|upload|write|insert|push|import|sync|invite|revoke|mark|assign|enable|disable|rename|archive|restore|upsert|patch)$"
)
# the same verbs in the languages the directory's tool names use, anywhere in the name
WRITES_ABROAD = re.compile(
    r"(?i)(?:^|[_.:/-])(?:obserwuj|przestan|dodaj|usun|zapisz|wyslij|utworz|zarezerwuj|anlegen|erstellen|loeschen|senden|speichern|buchen|hinzufuegen|crear|criar|crea|creer|cancelar|enviar|agendar|reservar|excluir|borrar|"
    r"eliminar|guardar|salvar|actualizar|atualizar|registrar|adicionar|agregar|prenota|invia|aggiungi|elimina|salva|envoyer|supprimer|ouvrir|deposer|executer|gestion|skapa|radera|spara|skicka|lagg_till|ajouter|reserver|enregistrer|aanmaken|verwijderen|opslaan|versturen|toevoegen|olustur|ekle|sil|gonder|kaydet)(?:[_.-]|$)"
)
# an action the entry's own sentence states, which outranks the record
STATED_WRITE = re.compile(r"(?i)(?:^|, |; |\band |\bthen )(?:also )?(?:creates|sends|updates|publishes|deletes|submits|cancels|edits|saves|adds|replies to|assigns|invites|archives|uploads|manages|controls|sets tags)\b(?! up\b)")
STATED_ACCOUNT = re.compile(r"(?i)\b(?:requires?|(?<!without )(?<!or )(?:requiring|needing)|needs?|with|using|under|from|in) (?:an?|the|your|their|a connected) (?:[\w'.-]+ ){0,3}(?:account|subscription|api key|sign-in)\b|\bafter (?:sign|log)")

_COUNTRIES = {
    "Argentina": "Argentin(?:a|e|ian)", "Australia": "Australian?", "Austria": "Austrian?", "Bangladesh": "Bangladeshi?", "Belgium": "Belgi(?:um|an)", "Brazil": "Brazil(?:ian)?",
    "Bulgaria": "Bulgaria", "Canada": "Canad(?:a|ian)", "Chile": "Chile(?:an)?", "China": "China", "Colombia": "Colombian?", "Costa Rica": "Costa Rican?", "Croatia": "Croatia", "Cyprus": "Cyprus",
    "Czechia": "Czech(?:ia| Republic)", "Denmark": "Denmark", "Ecuador": "Ecuador(?:ian)?", "Egypt": "Egypt(?:ian)?", "Estonia": "Estonia", "Finland": "Finland", "France": "France",
    "Germany": "Germany", "Ghana": "Ghana(?:ian)?", "Greece": "Greece", "Hong Kong": "Hong Kong", "Hungary": "Hungary", "Iceland": "Iceland", "India": "Indian?", "Indonesia": "Indonesia", "Ireland": "(?<!Northern )Ireland",
    "Israel": "Israeli?", "Italy": "Italy", "Japan": "Japan", "Jordan": "Jordanian", "Kazakhstan": "Kazakhstan", "Kenya": "Kenyan?", "Kuwait": "Kuwaiti?", "Latvia": "Latvia", "Lithuania": "Lithuania", "Luxembourg": "Luxembourg",
    "Malaysia": "Malaysian?", "Malta": "Malt(?:a|ese)", "Mexico": "(?<!New )Mexic(?:o|an)", "Moldova": "Moldovan?", "Morocco": "Morocc(?:o|an)", "Nepal": "Nepal", "Netherlands": "(?:the )?Netherlands", "New Zealand": "New Zealand",
    "Nigeria": "Nigerian?", "Norway": "Norway", "Pakistan": "Pakistani?", "Panama": "Panama(?:nian)?", "Peru": "Peru(?:vian)?", "Philippines": "(?:the )?Philippines?", "Poland": "Poland", "Portugal": "Portugal", "Qatar": "Qatari?",
    "Romania": "Romania", "Saudi Arabia": "Saudi(?: Arabian?)?", "Serbia": "Serbia", "Singapore": "Singapore(?:an)?", "Slovakia": "Slovakia", "Slovenia": "Slovenia", "South Africa": "South African?", "South Korea": "(?:South Korean?|(?<!North )Korea(?!n))",
    "Spain": "Spain", "Sri Lanka": "Sri Lankan?", "Sweden": "Sweden", "Switzerland": "(?:Switzerland|Swiss)", "Taiwan": "Taiwan(?:ese)?", "Thailand": "Thailand", "Tunisia": "Tunisian?", "Turkey": "(?:Turkey|Türkiye)", "Ukraine": "Ukraine",
    "United Arab Emirates": "(?:UAE|United Arab Emirates|Dubai|Abu Dhabi)", "United Kingdom": "(?:UK|United Kingdom|Britain|British(?! Columbia))", "United States": "(?:US|U\\.S\\.|USA|United States)(?! dollars?)", "Uruguay": "Uruguay(?:an)?",
    "Uzbekistan": "Uzbekistan", "Vietnam": "Vietnam",
}
# adjectives that are also languages count only in front of a word that is about the place
_PLACE_WORD = r"(?: \w+)? (?:law|laws|legislation|tax|taxes|VAT|company|companies|business|businesses|market|stock|stocks|court|courts|government|public|municipal|regulations?|statutes?|property|real estate|accounting|invoices?|payroll|bank|banks|banking|register|registry|cities|towns|postcodes?|customs|labou?r|employment|school|schools|universit\w+|households?|retailers?|shops?|stores?|suppliers?|patents?|trademarks?|pharmac\w+|railway|trains?)\b"
_ADJECTIVES = {"German": "Germany", "French": "France", "Italian": "Italy", "Spanish": "Spain", "Dutch": "Netherlands", "Polish": "Poland", "Portuguese": "Portugal", "Japanese": "Japan", "Korean": "South Korea", "Chinese": "China",
               "Turkish": "Turkey", "Greek": "Greece", "Czech": "Czechia", "Danish": "Denmark", "Swedish": "Sweden", "Norwegian": "Norway", "Finnish": "Finland", "Hungarian": "Hungary", "Romanian": "Romania", "Bulgarian": "Bulgaria",
               "Ukrainian": "Ukraine", "Vietnamese": "Vietnam", "Thai": "Thailand", "Indonesian": "Indonesia", "Croatian": "Croatia", "Serbian": "Serbia", "Slovak": "Slovakia", "Slovenian": "Slovenia", "Estonian": "Estonia", "Latvian": "Latvia", "Lithuanian": "Lithuania", "Irish": "Ireland"}
COUNTRY = [(c, re.compile(rf"\b{p}\b")) for c, p in _COUNTRIES.items()] + [(c, re.compile(rf"\b{a}{_PLACE_WORD}")) for a, c in _ADJECTIVES.items()]
COUNTRY_NAMES = set(_COUNTRIES)
# a country named only in one of these says where the company, its servers or its money is, not where the connector is of use
_PROPER = r"(?:the )?[A-Z][\w'-]+(?: [A-Z][\w'-]+)?"
ELSEWHERE = re.compile(
    rf"\bby an? (?:[\w-]+ ){{0,3}}(?:company|firm|studio|startup|team|developer) (?:based )?in {_PROPER}(?:, {_PROPER})?"
    rf"|(?:\bs\.r\.o\.|\bGmbH|\bLtd\.?|\bLimited|\bLLC|\bInc\.?|\bB\.V\.|\bBhd\.?|\bS\.L\.|\bS\.A\.|\bApS|\bOy|\bAB|\bAS),? (?:of |in |from )?{_PROPER}(?:, {_PROPER})?"
    rf"|\b(?:[Hh]osted|[Ss]tored|(?:on|to) servers) (?:\w+ )?in {_PROPER}(?:(?:,| and| or|, and) {_PROPER})*"
    r"|\b(?:EU|US|UK)(?:,? (?:or|and) (?:the )?(?:EU|US|UK))+ (?:data |hosting |cloud )?regions?\b|\b(?:EU|US|UK) (?:data|hosting|cloud) region\b"
    r"|(?<!\b[Ii]n )\b[A-Z]\w+ (?:real(?![- ]estate)|reais|yen|lira|z[lł]oty|rupees?|rupiah|pesos?|dollars?|pounds?|francs?|kron[ae]r?|kronor|rand|ringgit|yuan|renminbi|won|baht|dirhams?|shekels?)\b"
)


def countries(text):
    text = ELSEWHERE.sub(" ; ", text)
    found = {c for c, p in COUNTRY if p.search(text)}
    return sorted(found) if len(found) <= 5 else []  # a long list is coverage of the world, not a place


def facets_of(entry, record):
    out = {}
    text = " ".join(f"{record.get('one_liner') or ''} . {record.get('description') or ''}".split()).replace("’", "'")
    tools = record.get("tool_names") or []
    hit = NO_ACCOUNT.search(text)
    if hit and not ACCOUNT_TOO.search(text) and not any(ACCOUNT_TOOL.search(t) for t in tools) and not STATED_ACCOUNT.search(entry["description"]):
        out["no_account"] = True
    if READ_ONLY.search(text) and not READ_ONLY_PART.search(text) and entry_id(entry["name"]) not in NOT_READ_ONLY and tools and not any(WRITES.search(t) or WRITES_LAST.search(t) or WRITES_ABROAD.search(t) for t in tools) and not STATED_WRITE.search(entry["description"]):
        out["read_only"] = True
    places = countries(f"{entry['name']} . {entry['description']}")
    if places:
        out["countries"] = places
    return out


def facets(data, rows, servers):
    matched, _ = feed_diff.match_feed_to_list(servers, data["connectors"])
    record = {}
    for j, (i, how) in matched.items():
        if how == "exact" or i not in record:
            record[i] = servers[j]
    for i, e in enumerate(data["connectors"]):
        row = rows.setdefault(entry_id(e["name"]), {})
        for key in ("no_account", "read_only", "countries"):
            row.pop(key, None)
        row.update(facets_of(e, record.get(i, {})))


# ---- file -----------------------------------------------------------------
def load():
    return json.loads(SIGNALS.read_text(encoding="utf-8"))["entries"]


def problems(rows):
    """Schema only. A row for an id that is no longer listed is harmless: the export skips it and the next run drops it."""
    bad = []
    for i, row in rows.items():
        if not isinstance(row, dict) or not row or set(row) - set(FIELDS):
            bad.append(f"{i}: keys must be a non-empty subset of {FIELDS}")
            continue
        if ("checked" in row) != ("url" in row):
            bad.append(f"{i}: checked and url go together")
        if any(k in row and row[k] is not True for k in ("no_account", "read_only")):
            bad.append(f"{i}: a flag is true or absent")
        if "countries" in row and (not isinstance(row["countries"], list) or not 1 <= len(row["countries"]) <= 5 or row["countries"] != sorted(set(row["countries"])) or set(row["countries"]) - COUNTRY_NAMES):
            bad.append(f"{i}: countries must be 1 to 5 known names, sorted")
        if "checked" in row:
            check_iso_date(row["checked"], f"data/signals.json {i}.checked")
    return bad


def save(data, rows):
    listed = {entry_id(e["name"]) for e in data["connectors"]}
    rows = {i: {k: row[k] for k in FIELDS if k in row} for i, row in sorted(rows.items()) if row and i in listed}
    bad = problems(rows)
    if bad:
        raise SystemExit(f"refusing to write data/signals.json: {bad[:5]}")
    body = ",\n".join(f"{json.dumps(i, ensure_ascii=False)}: {json.dumps(r, ensure_ascii=False)}" for i, r in rows.items())
    SIGNALS.write_text('{"entries": {\n' + body + "\n}}\n", encoding="utf-8")  # one entry a line, so a diff reads
    return rows


def selftest():
    F = lambda text, tools=("get_x",), name="Acme", desc="Looks things up.": facets_of({"name": name, "description": desc}, {"one_liner": "", "description": text, "tool_names": list(tools)})
    cases = [
        ("plain no-account line", F("Looks up prices. No account needed."), {"no_account": True}),
        ("needs no account", F("The connector needs no account."), {"no_account": True}),
        ("partly open", F("Without an account you can search. Sign in to save."), {}),
        ("no account to look, one to act", F("No account needed to browse. With your Acme account you can order."), {}),
        ("read-only, no writes", F("Every tool is read-only."), {"read_only": True}),
        ("read-only is a choice", F("Choose read-only or read and write access."), {}),
        ("read-only claim, writing tool", F("This connector is read-only.", ("create_item",)), {}),
        ("a noun that looks like a write", F("This connector is read-only.", ("get_work_order",)), {"read_only": True}),
        ("country in the entry text", F("", name="Acme", desc="Looks up Swiss payroll rules."), {"countries": ["Switzerland"]}),
        ("a language is not a country", F("", desc="Answers in German, French and Italian."), {}),
        ("a language word about the place", F("", desc="Searches German court rulings."), {"countries": ["Germany"]}),
        ("no account, for some of it", F("No account or key is needed for the current and previous seasons."), {}),
        ("a key changes what it does", F("No account needed. Without an Acme agent key, your question is unlisted."), {}),
        ("works without a key", F("No account needed. It works without an API key."), {"no_account": True}),
        ("said of the website", F("Acme.com is free and needs no account or login."), {}),
        ("a tool that sells a plan", F("No account, no key, no quota.", ("get_x", "subscribe_broker_pro")), {}),
        ("read-only, in part", F("All price, report and estimate tools are read-only."), {}),
        ("read-only, most of it", F("More than 80 tools, most of them read-only."), {}),
        ("read-only, the rest of it", F("It can create invoices. All other actions are read-only."), {}),
        ("read-only, but the entry states a write", F("Reports are read-only.", desc="Reads sales in Acme, replies to reviews and shows stock."), {}),
        ("no account, but the entry states one", F("No account needed.", desc="Reads orders from a connected Acme account."), {}),
        ("no account, and the entry says so", F("No account needed.", desc="Lists rates without storing input or requiring an account."), {"no_account": True}),
        ("read-only and open", F("It is read-only and needs no account."), {"no_account": True, "read_only": True}),
        ("no account is needed", F("No account is needed, and questions are not stored."), {"no_account": True}),
        ("an account is needed", F("No login page here, no sign-in. An Acme account is needed."), {}),
        ("no account, to look only", F("No account is required to browse the catalog."), {}),
        ("no account, but a paid key", F("No account is needed; the checks require an access key (9.90 a day)."), {}),
        ("read-only, all five", F("All five tools are read-only."), {"read_only": True}),
        ("a write in Polish", F("This connector is read-only.", ("szukaj", "obserwuj")), {}),
        ("the company's address", F("", desc="Posts to social networks. Hosted in the EU by Acme s.r.o., Brno, Czech Republic."), {}),
        ("a company in, and a use elsewhere", F("", desc="Built by a small company in Brno, Czech Republic, for shops in Poland."), {"countries": ["Poland"]}),
        ("a search for companies in a country", F("", desc="Finds any company in Poland."), {"countries": ["Poland"]}),
        ("a hosting region", F("", desc="Opens a library in the EU or US region."), {}),
        ("rules of two countries", F("", desc="Checks UK and US advertising rules."), {"countries": ["United Kingdom", "United States"]}),
        ("a currency with a country's name", F("", desc="Shows the US dollar against the Brazilian real."), {}),
        ("a shop's own currency", F("", desc="Books kayak tours priced in Australian dollars."), {"countries": ["Australia"]}),
        ("real estate is not a currency", F("", desc="Looks up US real estate licenses."), {"countries": ["United States"]}),
        ("no account, no key", F("No account, no API key."), {"no_account": True}),
        ("a word that only starts like a write", F("This connector is read-only.", ("address_lookup", "vat_rate", "postcode")), {"read_only": True}),
        ("read-only said of one tool", F("Ask sends your message. Three read-only tools return the price list."), {}),
        ("read-only said of the searches", F("Search tools are read-only. Publishing always needs your email."), {}),
        ("read-only until a box is ticked", F("You choose the access level. Read only is the default."), {}),
        ("read-only, with write tools on request", F("14 read-only tools by default and 5 opt-in safe write tools."), {}),
        ("read-only, and says it has no write tool", F("The connector is read-only. There is no write tool."), {"read_only": True}),
        ("a write verb at the end of the name", F("This connector is read-only.", ("acme_contact_list", "acme_contact_create")), {}),
        ("a noun at the end that looks like a write", F("This connector is read-only.", ("get_client_update", "acme_get_comp_set", "calculate_pay")), {"read_only": True}),
        ("a write in camel case", F("This connector is read-only.", ("createItem",)), {}),
        ("regions of one country", F("", desc="Compares prices across US regions."), {"countries": ["United States"]}),
        ("a list tool named for a noun that is also a verb", F("This connector is read-only.", ("get_rate", "list_book")), {"read_only": True}),
        ("dollars are not a place", F("", desc="Shows prices in US dollars."), {}),
    ]
    cases += [(f"page names {n!r}", names_product(n, p), want) for n, p, want in [
        ("Kiln 3D Printing", "Kiln: your AI can make real things", True), ("Acme Notes", "Example Domain", False), ("AI Search", "AI search for everyone", True),
        ("Travel Planner", "Some Agency: travel services", False), ("뚜띠 (tutti)", "뚜띠 · 클래식", True)]]
    bad = 0
    for why, got, want in cases:
        bad += got != want
        print(("  ok   " if got == want else "  FAIL ") + why + ("" if got == want else f"  got {got!r} want {want!r}"))
    for why, rows in [("an unknown field", {"a": {"x": 1}}), ("a date with no url", {"a": {"checked": "2027-01-01"}}), ("a false flag", {"a": {"read_only": False}}), ("an unknown country", {"a": {"countries": ["Atlantis"]}})]:
        ok = bool(problems(rows))
        bad += not ok
        print(("  ok   " if ok else "  FAIL ") + f"refuses {why}")
    if bad:
        raise SystemExit("signals self-test failed")
    print("  self-test passed")


def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        return selftest()
    rows = load()
    if "--check" in args:
        bad = problems(rows)
        if bad:
            raise SystemExit(f"data/signals.json: {len(bad)} problem(s): {bad[:5]}")
        return print(f"data/signals.json is well formed: {len(rows):,} rows")
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if args[:1] == ["pages"]:
        only = args[args.index("--only") + 1] if "--only" in args else None
        n = pages(data, rows, datetime.date.today().isoformat(), "--doh" in args, only)
        print(f"read {n:,} pages")
    elif args[:1] == ["facets"] and "--feed" in args:
        raw = json.loads(Path(args[args.index("--feed") + 1]).read_text(encoding="utf-8"))
        facets(data, rows, raw["servers"] if isinstance(raw, dict) else raw)
    else:
        raise SystemExit(__doc__)
    rows = save(data, rows)
    print({k: sum(k in r for r in rows.values()) for k in FIELDS[1:]}, f"of {len(data['connectors']):,} entries")


if __name__ == "__main__":
    main()
