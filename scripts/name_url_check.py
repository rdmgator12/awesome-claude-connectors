#!/usr/bin/env python3
"""Flag listings whose URL looks like a misspelling of their own name.

Usage:
    python3 scripts/name_url_check.py              # report to stdout, exit 1 if anything is flagged
    python3 scripts/name_url_check.py --selftest   # prove the detector on known cases, then report
    python3 scripts/name_url_check.py --quiet      # exit code only

Why this exists: the link checker can only catch a wrong URL when the wrong URL
happens to be DEAD. BirdSift was listed at birsift.com (missing the "d" from its
own name) and was caught on 2026-09-15 only because that domain has no DNS
record (issue #17). Had the misspelling landed on a live domain -- a parking
page, a squatter, or an unrelated company -- it would have passed every check in
this repo and shipped indefinitely. Kinetik, in the same sweep, is correctly
listed at kineto.app while kinetik.com is a natural gas midstream operator on
the NYSE; "correcting" the domain to match the name would have been the bug.

So this is a REPORT, never an autofix. Each hit needs a human to open the site
and read it. Stdlib only. Exit 0 when clean, 1 when something is flagged.

The signal: name and domain root that are near-identical but where NEITHER
contains the other. Containment is what separates a typo from a brand
convention -- "recall" is inside "recallai" (Recall.ai), "datadog" is inside
"datadoghq" (Datadog), but "birsift" and "birdsift" contain neither.
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "connectors.json"

MIN_LEN = 5        # below this, edit distance is meaningless
MAX_DIST = 2       # a typo is one or two characters; more is a different brand

# Pairs a human has opened and read. A near-miss that is NOT a typo belongs here
# with the evidence, so the check fails only on something new. Verified 2026-09-15.
VERIFIED = {
    ("Kinetik", "kineto.app"):
        "site says 'Kinetik' and matches the listing; kinetik.com is Kinetik Holdings (NYSE: KNTK), a gas midstream operator",
    ("Attribution MCP", "www.attributionapp.com"):
        "vendor brand is Attribution, domain adds 'app'; 'MCP' is the connector suffix, not part of the company name",
    ("BusyCal", "www.busymac.com"):
        "BusyMac is the company, BusyCal the product; the path /busycal is the product page",
    ("Pace AI", "www.pacehq.ai"):
        "vendor brand is Pace, domain adds 'hq'",
    ("Plan@Job", "planajob.com"):
        "site title is 'Plan@Job | The AI CRM for contractors'; the domain spells the '@' as 'a'",
    ("NoveLand", "novel-land.com"):
        "site title is 'トップページ | NoveLand' (a Japanese novel platform); the domain hyphenates the brand",
    ("Better Angles", "beterangles.com"):
        "site title is 'Better Angles · El CRM para infoproductores' (verified 2026-10-08); the vendor's domain drops a 't'",
    ("C8 FX Hedge", "c8hedge.com"):
        "site title is 'C8 Hedge — AI-Powered FX Hedging' (verified 2026-10-08); 'FX' is a descriptor, not part of the brand",
    ("Sgewise", "segwise.ai"):
        "the catalog spells the name 'Sgewise' (slug sgewise); the vendor is Segwise and the site is its product page (verified 2026-10-08)",
    ("Glo Invoie", "gloinvoice.com"):
        "site title is 'Glo Invoice — Invoicing, Estimates & Payments for Service Businesses'; the catalog name drops a 'c' (verified 2026-10-19)",
    ("SecureSMTP", "securessmtp.com"):
        "site title is 'Transactional email API and SMTP service — SecureSMTP'; the vendor's domain doubles the 's' (verified 2026-10-19)",
    ("Clerq MCP", "www.clerq-ip.com"):
        "site title is 'Clerq | Home'; the domain adds '-ip' and 'MCP' is the connector suffix (verified 2026-10-19)",
    ("Dýrabær", "dyrabaer.is"):
        "site title is 'Dýrabær – gæludýrabúð ...'; the domain transliterates 'ý' and 'æ' (verified 2026-10-19)",
    ("LinkDrop", "www.lnkdrp.com"):
        "site title is 'LinkDrop - Trackable PDF share links for AI agents'; the domain drops the vowels (verified 2026-10-19)",
    ("StrategyX", "www.strategyexe.com"):
        "site title is 'Home | Strategy Execution Software | StrategyX'; the domain spells out 'execution' (verified 2026-10-19)",
    ("LeadBot AI", "leadbotapp.com"):
        "site title is 'LeadBot AI — Chatbot that books appointments'; the domain adds 'app' and 'AI' is a descriptor (verified 2026-10-30)",
    ("Bonussøk", "www.bonussok.no"):
        "site title is 'Bonussøk – Finn ledige bonusbilletter med SAS EuroBonus'; the domain transliterates 'ø' (verified 2026-11-22)",
    ("Drict", "drint.io"):
        "product page drint.io/drict is titled 'Drict — label law check for 57 countries'; Drint is the vendor (verified 2026-11-22)",
    ("Drisp", "drint.io"):
        "product page drint.io/drisp is titled '... · Drisp'; Drint is the vendor (verified 2026-11-22)",
    ("K-Sports Info", "ksportinfo.com"):
        "site footer names EXAON Co., Ltd., the feed's author; the domain drops the 's' of 'Sports' (verified 2026-11-22)",
    ("Khao Lak Ausflüge", "khao-lak-ausfluege.de"):
        "site title names Khao Lak Ausflüge; the domain spells 'ü' as 'ue' (verified 2026-11-22)",
    ("Control", "cntrl.site"):
        "the feed's own author URL; the site brands itself Control and drops the vowels in its domain (verified 2026-11-22)",
    ("Flash AI", "www.flash-app.dev"):
        "site title is 'Flash ∞ AI™: One Workspace. Infinite Possibilities.'; the domain adds 'app' (verified 2026-11-22)",
    ("Salapp", "sal-ai.vn"):
        "site title is 'SAL - AI | ...'; the catalog name runs 'SAL' and 'app' together (verified 2026-11-22)",
    ("Yuno MCP", "yunoapp.eu"):
        "site title is 'Yuno ... Tickets, VIP Tables & Drinks for Nightlife'; the domain adds 'app' and 'MCP' is the connector suffix (verified 2026-11-22)",
    ("Legal LexFlow", "legalexflow.com"):
        "site title is 'Legal LexFlow — atendimento 24h no WhatsApp do seu escritório'; the domain collapses the doubled 'l' (verified 2026-12-08)",
    ("NXTL eSIM", "nxtlsim.com"):
        "site title is 'NXTL eSIM — Global Pay-As-You-Go Data eSIM for 180+ Countries'; the domain drops the 'e' of 'eSIM' (verified 2026-12-08)",
    ("Podatek Giełdy", "podatekgieldy.pl"):
        "site title is 'Darmowy kalkulator giełdowy — podatek giełdowy PIT-38 | Podatek Giełdy'; the domain transliterates Polish 'ł' to 'l' (verified 2026-12-08)",
    ("Rapid Reports", "rpdreports.com"):
        "site title is '3D Roof Measurement, Roof Designer & Solar Reports, $10 a Roof | Rapid Reports'; the domain drops the vowels of 'Rapid' (verified 2026-12-08)",
    ("Relic AI", "relic-app.com"):
        "site title is 'Relic AI: AI Second Brain for Links, PDFs & YouTube'; the domain adds '-app' and 'AI' is a descriptor (verified 2026-12-08)",
    ("Schedule & Chill", "schedulenchill.com"):
        "site title is 'Free Social Media Scheduler + MCP Server | Schedule & Chill'; the domain spells '&' as 'n' (verified 2026-12-08)",
    ("UstaYakın", "ustayakin.com"):
        "site title is 'Usta bul: tesisat, elektrik, kombi, çilingir · UstaYakın'; the domain transliterates Turkish 'ı' to 'i' (verified 2026-12-08)",
    ("Wärmepumpen-Vorcheck", "waermepumpen-vorcheck.de"):
        "site title is 'Wärmepumpen-Check kostenlos: ca. 1 Minute, ohne Anmeldung'; the domain transliterates German 'ä' as 'ae' (verified 2026-12-08)",
    ("FRCEM Mentor", "www.frcementor.com"):
        "site title is 'FRCEM Final SBA Question Bank & Coaching | FRCEM Mentor'; the domain shares one 'm' between 'FRCEM' and 'Mentor' (verified 2026-12-14)",
    ("Grünerator", "gruenerator.eu"):
        "site title is 'Grünerator - Grüne KI'; the domain transliterates German 'ü' as 'ue' (verified 2026-12-14)",
    ("Gülenler Altın", "gulenleraltin.com"):
        "site title is 'Altın Takı Modelleri | Gülenler Altın'; the domain transliterates Turkish 'ü' and 'ı' (verified 2026-12-14)",
    ("Meeting Notes AI", "meetingnoteai.com"):
        "site title is 'AI Meeting Notes & Transcription | Meeting Notes AI'; the domain drops the 's' of 'Notes' (verified 2026-12-14)",
    ("ParcelHeaven", "parcelsheaven.com"):
        "site title is 'Free Parcel Tracking by Tracking Number | ParcelHeaven'; the domain adds an 's' after 'parcel' (verified 2026-12-14)",
    ("Statsprøven", "statsproven.no"):
        "site title is 'Statsprøven: statsborgerprøven og samfunnskunnskapsprøven'; the domain transliterates Norwegian 'ø' as 'o' (verified 2026-12-14)",
    ("Swiss Kosher", "swiss-koscher.ch"):
        "site title is 'Swiss Koscher — the Swiss kosher list and kosher scanner app'; the catalog name is the English spelling, the site and its domain use the German 'Koscher' (verified 2026-12-14)",
    ("CreonOS", "www.creonai.io"):
        "product page creonai.io/connect is titled 'Use CreonOS in Claude, ChatGPT and Cursor'; CreonAI is the vendor (verified 2026-12-14)",
    ("TipTalk", "tipstalks.com"):
        "site title is 'TipTalk · Votre plan 2D devient un modèle BIM éditable'; the domain adds an 's' to each word (verified 2026-12-14)",
    ("WeValue AI", "www.wevalueuae.ae"):
        "site title is 'WeValue App — AI Property Valuation Assistant'; the domain adds 'uae' and 'AI' is a descriptor (verified 2026-12-14)",
    ("Yapı Arenası", "yapiarenasi.com"):
        "site title is 'YapiArenasi.com — Yapı İhtiyaçlarının Buluşma Noktası | Yapı Arenası'; the domain transliterates Turkish 'ı' to 'i' (verified 2026-12-14)",
    ("abacusTax", "abacus-ai.it"):
        "site title is 'abacusTax - Software per il contenzioso tributario'; the vendor domain uses 'abacus-ai' (verified 2026-12-18)",
    ("Atalı Kuyumculuk", "atalikuyumculuk.com"):
        "product page atalikuyumculuk.com/claude is titled 'Claude ile Kullanım: Atalı Kuyumculuk MCP Bağlayıcısı'; the domain transliterates Turkish 'ı' to 'i' (verified 2026-12-18)",
    ("Casa × Truth", "casaxtruth.eu"):
        "product page casaxtruth.eu/en/mcp is titled 'AI & API Integration for Professionals (MCP) Spain'; the domain writes '×' as 'x' (verified 2026-12-18)",
    ("CPZAI", "ai.cpz-lab.com"):
        "site title is 'CPZAI: The AI-Native Systematic Trading Operating System'; CPZ Lab is the vendor (verified 2026-12-18)",
    ("Kıbrısyolcu", "www.kibrisyolcu.com"):
        "site title is 'Kıbrısyolcu — Kuzey Kıbrıs Araç Kiralama'; the domain transliterates Turkish 'ı' to 'i' (verified 2026-12-18)",
    ("Screen Recorder for AI", "screenrecordforai.com"):
        "site title is 'Screen Recorder for AI | Record your screen for ChatGPT and Claude'; the domain shortens 'recorder' to 'record' (verified 2026-12-18)",
    ("Sentinel Risk Group", "sentinelriskgrp.com"):
        "site title is 'Sentinel Risk Group | AI Risk Assessment & Certification'; the domain abbreviates 'Group' to 'grp' (verified 2026-12-18)",
    ("Tezgah", "tzgah.com"):
        "site title is 'Tezgah – İşletme Yönetimi ve Servis Takip Programı'; the domain drops the 'e' in 'Tezgah' (verified 2026-12-18)",
    ("violetCRM", "www.violetxxm.com"):
        "SPA title is 'violet[XX]M' matching author, og:site_name='violetCRM', og:title='violetCRM — practical CRM for growing SMB teams' (verified 2026-12-18)",
    ("Widełki Płacowe", "widelkiplacowe.pl"):
        "site title is 'Widełki płacowe i kalkulatory wynagrodzeń 2026'; the domain transliterates Polish 'ł' to 'l' (verified 2026-12-18)",

    ("UYO eSIM", "www.uyosim.com"):
        "og:site_name is 'UYO eSIM'; the domain runs UYO and SIM together (verified 2027-01-01)",
    ("NoWaste MCP", "www.nowasteapp.com"):
        "site title is 'NoWaste - Food Inventory App for Fridge, Freezer & Pantry'; the domain adds 'app' (verified 2027-01-01)",
    ("Colada Ads", "ads.coladaapp.io"):
        "og:site_name is 'Colada Ads'; the domain adds 'app' (verified 2027-01-01)",
    ("Obscure Exhibit", "www.obscurexhibit.com"):
        "og:site_name is 'Obscure Exhibit'; the domain shares one 'e' between the two words (verified 2027-01-01)",
    ("Venster", "vnstr.nl"):
        "og:site_name is 'Venster' (a Dutch journey planner); the domain drops the vowels (verified 2027-01-01)",
    ("SVI Investing", "app.svinvesting.com"):
        "site title is 'SVI - Systematic Value Investing' and the catalog author is SVI Investing; the domain shares the 'I' (verified 2027-01-01)",
    ("Any&All", "anynall.com"):
        "og:site_name is 'Any & All'; the domain spells the '&' as 'n' (verified 2027-01-01)",
    ("Avantajım Net", "avantajimnet.com"):
        "og:site_name is 'Avantajım Net'; the domain writes the dotless i as 'i' (verified 2027-01-01)",
    ("Hỏi đáp luật", "hoidapluat.vn"):
        "og:site_name is 'Hỏi đáp luật'; the domain is the name without Vietnamese marks (verified 2027-01-01)",
    ("Traditional Zürich", "traditional-zuerich.ch"):
        "og:site_name is 'Traditional Zürich'; the domain writes the umlaut as 'ue' (verified 2027-01-01)",
    ("MDING AI", "ai-api.mdinggn.com"):
        "page title closes with 'MDING AI' and the catalog author is MDINGGN SOLUTION TECH (verified 2027-01-01)",
    ("Mini in München", "miniinmuenchen.de"):
        "site title opens with 'Mini in München'; the domain writes the umlaut as 'ue' (verified 2027-01-01)",
    ("뚜띠 (tutti)", "2utti.com"):
        "og:site_name is '뚜띠', read tutti; the domain writes it '2utti' (verified 2027-01-01)",
    ("Cypher AI", "cypherbio.ai"):
        "og:site_name is 'Cypher AI' (a life-science lab notebook); the domain adds 'bio' (verified 2027-01-01)",
    ("Habits Shape Life", "habit-shape-life.pages.dev"):
        "page title is 'Habits Shape Life'; the host drops the 's' (verified 2027-01-01)",
    ("CertIndex", "www.ctindex.io"):
        "og:site_name is 'CertIndex'; the domain shortens it to 'ctindex' (verified 2027-01-01)",
    ("Future Micro Mold Lab", "www.futuremicromoldllc.com"):
        "site title opens with 'Future Micro Mold' and the catalog author is Future Micro Mold LLC (verified 2027-01-01)",
}


def norm(s: str) -> str:
    """Lowercase, strip accents and every non-alphanumeric character."""
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]", "", s.lower())


def lev(a: str, b: str) -> int:
    """Levenshtein distance, iterative two-row."""
    if a == b:
        return 0
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


# Multi-part public suffixes and shared PaaS hosting domains whose trailing two
# labels are not the vendor's brand label (sorted longest-first at match time).
MULTI_PART_SUFFIXES = (
    ".co.uk", ".org.uk", ".ac.uk", ".gov.uk",
    ".com.au", ".net.au", ".org.au",
    ".com.br", ".org.br", ".net.br",
    ".co.jp", ".ne.jp", ".or.jp",
    ".co.kr", ".or.kr",
    ".co.in", ".co.nz", ".co.za", ".co.il", ".co.id", ".co.th",
    ".com.sg", ".com.tw", ".com.hk", ".com.mx", ".com.tr", ".com.ar",
    ".com.co", ".com.pl", ".com.ua", ".com.vn", ".com.my", ".com.ph",
    ".com.cn", ".com.es", ".com.pe", ".com.sa", ".com.eg",
    ".vercel.app", ".netlify.app", ".pages.dev", ".github.io",
    ".workers.dev", ".onrender.com", ".fly.dev", ".herokuapp.com",
    ".web.app", ".firebaseapp.com", ".railway.app", ".replit.app",
    ".lovable.app", ".azurewebsites.net", ".run.app", ".streamlit.app",
)


def domain_root(host: str) -> str:
    """Registrable-ish label: drop www., multi-part suffixes/PaaS hosts or TLD, and leading subdomains."""
    host = re.sub(r"^www\.", "", host.lower())
    for suf in MULTI_PART_SUFFIXES:
        if host.endswith(suf) and len(host) > len(suf):
            return host[: -len(suf)].split(".")[-1]
    return host.rsplit(".", 1)[0].split(".")[-1]


def suspicious(name: str, host: str):
    """Return the edit distance if this pair looks like a typo, else None."""
    n, r = norm(name), norm(domain_root(host))
    if len(n) < MIN_LEN or len(r) < MIN_LEN:
        return None
    if n in r or r in n:
        return None                      # brand + suffix, not a misspelling
    d = lev(n, r)
    return d if 0 < d <= MAX_DIST else None


def selftest() -> None:
    """A detector nobody has seen fail proves nothing. Break it on known cases."""
    cases = [
        ("BirdSift", "www.birsift.com", 1, "the real typo, from issue #17"),
        ("Recall.ai", "recall.ai", None, "brand repeating its own TLD"),
        ("Datadog", "www.datadoghq.com", None, "brand + hq"),
        ("Kinetik", "kineto.app", 2, "genuine near-miss that is NOT a typo -- needs a human"),
        ("Square", "squareup.com", None, "brand + up"),
        ("BirdSift", "www.birsift.co.uk", 1, "typo under a multi-part ccTLD"),
        ("BirdSift", "birsift.vercel.app", 1, "typo under a shared PaaS hosting suffix"),
    ]
    for name, host, want, why in cases:
        got = suspicious(name, host)
        status = "ok " if got == want else "FAIL"
        print(f"  {status} {name:12s} {host:22s} want={want} got={got}   ({why})")
        if got != want:
            sys.exit("detector self-test failed -- do not trust this run")
    print("  self-test passed\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--selftest", action="store_true", help="run the detector self-test first")
    ap.add_argument("--quiet", action="store_true", help="exit code only, no report")
    args = ap.parse_args()

    if args.selftest:
        selftest()

    data = json.loads(DATA.read_text())
    items = data if isinstance(data, list) else data.get("connectors", data.get("items", []))

    hits = []
    flagged_keys = set()
    for c in items:
        m = re.match(r"https?://([^/?#]+)", c.get("url") or "")
        if not m:
            continue
        host = m.group(1)
        d = suspicious(c.get("name", ""), host)
        if not d:
            continue
        key = (c.get("name"), host)
        flagged_keys.add(key)
        note = VERIFIED.get(key)
        hits.append((d, c.get("name"), c.get("url"), note))
    stale_verified = sorted(set(VERIFIED) - flagged_keys)
    hits.sort(key=lambda h: (h[3] is not None, h[0], h[1]))
    new_hits = [h for h in hits if h[3] is None]

    if not args.quiet:
        print(f"scanned {len(items)} listings -- typo-shaped pairs: {len(hits)} "
              f"({len(new_hits)} unverified, {len(hits) - len(new_hits)} previously verified)")
        for d, name, url, note in hits:
            if note is None:
                print(f"  NEW    d={d}  {name:34s} {url}")
        for d, name, url, note in hits:
            if note is not None:
                print(f"  ok     d={d}  {name:34s} {url}\n           verified: {note}")
        if stale_verified:
            print("\nSTALE VERIFIED entries (no longer listed or no longer flagged):")
            for name, host in stale_verified:
                print(f"  STALE  {name:34s} {host}")
        if new_hits:
            print("\nEach hit needs a human to open the site and read it. A near-miss is not")
            print("proof of a typo: Kinetik is correctly at kineto.app, and kinetik.com is an")
            print("unrelated NYSE-listed pipeline company.")
    return 1 if (new_hits or stale_verified) else 0


if __name__ == "__main__":
    sys.exit(main())
