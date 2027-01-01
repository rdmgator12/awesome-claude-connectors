#!/usr/bin/env python3
"""data/connectors.json -> site-data/, the website's read-only feed.

Usage:
    python3 scripts/export_site_data.py           # write site-data/, record new changes
    python3 scripts/export_site_data.py --check   # CI: fail if site-data/ is stale
    python3 scripts/export_site_data.py --selftest  # CI: prove the id rule, the change log and the editorial checks on planted cases

Why a separate export: data/connectors.json is about 6 MB and shaped for the
README generator. A browser wants small files it can fetch lazily and a
stable id per entry for its URLs. This script derives both from the same data,
so the site can never disagree with the list: same entries, same text, same
order. Stdlib only. Output is deterministic (no timestamps beyond the data's own
dates), so --check is a byte comparison. The one clock read is the date on a
change the export records in data/changes.json when it writes; --check never
records.

Layout (schema_version 1):
    site-data/index.json               meta, categories with counts and file names
    site-data/search.json              id, name, category slug, marker and first-seen date
                                       ("added") per listed entry (search by name here; full
                                       text lives in the category files)
    site-data/categories/<slug>.json   full entries of one category
    site-data/held.json                Held for Verification rows
    site-data/editorial.json           featured picks and collections, from data/editorial.json
    site-data/stacks.json              Splices (once Connector Snap Stacks), parsed from docs/stacks/*.md
    site-data/changes.json             ids added, removed and renamed per dated change, newest first,
                                       from data/changes.json
    site-data/moved.json               where an old id leads now: the id it was renamed to, or the date
                                       it left and whether it is held or no longer listed

Entry ids are slugs of the entry name ("Google Drive" -> "google-drive"). Names
are unique case-insensitively, but slugging drops punctuation and Latin accents,
so two names can share a slug ("PDF Viewer" / "pdf-viewer", "Agora" / "Ágora").
Those get a hand-picked id in ID_OVERRIDES, and any new collision fails loud
rather than being numbered, so an id never silently changes meaning. A renamed
entry gets a new id. Names in other scripts keep their letters whole: kana keep
their voiced marks and Hangul stays composed.

First-seen dates come from data/changes.json, the record of when each id joined
or left the listed set (rebuilt from git history up to 2026-11-22 by
scripts/backfill_changes.py, appended by this script since). "added" is the date
an entry was first listed here, not the date Anthropic added it to the catalog.
A renamed entry keeps its date, and so does an id that leaves and comes back.
When data/connectors.json and the record disagree, a plain run appends a change
dated today (a name that changed while its URL stayed is recorded as a rename)
and --check fails, so CI never needs the git history.

Schema changes add fields and never repurpose one; a breaking change bumps
schema_version. Four optional fields come from data/signals.json, and each is
there only when known: checked (the last date the link answered and named the
product), no_account, read_only and countries. A missing field means "not
stated", never "no". Planned, not yet in the data: per-tool permission flags.
"""

import datetime
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

from generate_readme import normalized_url, text_problems, unsafe_chars, url_errors

REPO = Path(__file__).resolve().parent.parent
DATA = REPO / "data" / "connectors.json"
EDITORIAL = REPO / "data" / "editorial.json"
CHANGES = REPO / "data" / "changes.json"
SIGNALS = REPO / "data" / "signals.json"
STACKS = REPO / "docs" / "stacks"
OUT = REPO / "site-data"
SCHEMA_VERSION = 1
# Names whose slug collides with another entry's: a person picks each id once.
ID_OVERRIDES = {
    "PDF Viewer": "pdf-viewer",
    "pdf-viewer": "pdf-viewer-quickstarts",
    "Agora": "agora",
    "Ágora": "agora-red",
    # slug() has no rule for Sinhala vowel signs; the name carries its own Latin spelling
    "Nivadu (නිවාඩු) — Sri Lankan holidays": "nivadu-sri-lankan-holidays",
}
# marker -> tier. An unmarked entry is partner tier or predates feed-tier sync, so
# it gets null rather than a guess.
TIER = {"A": "anthropic", "C": "community"}
MARKERS = {
    "A": "Built and maintained by Anthropic",
    "C": "Community badge in the in-app catalog: published by Anthropic, built by a third party",
}


# Marks a slug may drop without changing a letter: an accent left with no base
# letter, emoji selectors and keycaps, and the optional pointing of Arabic and Hebrew.
LOOSE_MARK = re.compile(
    r"[\u0300-\u036f\u20d0-\u20ff\ufe00-\ufe0f"
    r"\u0591-\u05c7\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]"
)


def slug(text):
    """Slug of a name. Latin letters lose their accents; every other script keeps
    its letters whole and NFC-composed (URLs allow them). A mark with no rule here
    stops the export, so a name is never slugged into a different word."""
    kept, latin = [], False
    for c in unicodedata.normalize("NFKD", text):
        if unicodedata.combining(c):
            if latin:
                continue
        else:
            latin = unicodedata.name(c, "").startswith("LATIN")
        kept.append(c)
    t = unicodedata.normalize("NFC", "".join(kept)).lower()
    for c in t:
        if unicodedata.category(c)[0] == "M" and not LOOSE_MARK.match(c):
            raise SystemExit(
                f"slug() has no rule for {unicodedata.name(c, hex(ord(c)))} in "
                f"{text!r}: decide how that script slugs before the name gets an id"
            )
    t = "".join(c for c in t if unicodedata.category(c)[0] != "M")
    t = re.sub(r"[^\w]+", "-", t, flags=re.UNICODE).strip("-_")
    return re.sub(r"[-_]+", "-", t)


def entry_id(name):
    return ID_OVERRIDES.get(name) or slug(name) or "entry"


def selftest():
    """An id rule nobody has seen fail proves nothing. Break it on known names."""
    cases = [
        ("Café Über", "cafe-uber", "Latin accents fold"),
        ("PDF Viewer", "pdf-viewer", "spaces and case"),
        ("a_b -- c", "a-b-c", "punctuation runs collapse"),
        ("O´Hoi", "o-hoi", "a spacing accent is punctuation"),
        ("わだち", "わだち", "hiragana keeps its voiced mark"),
        ("クラウド会計", "クラウド会計", "katakana keeps its voiced mark"),
        ("ﾃﾞｰﾀ", "データ", "half-width kana compose"),
        ("한글 Notes", "한글-notes", "Hangul stays composed"),
        ("Йога", "йога", "Cyrillic keeps its breve"),
        ("كِتَاب", "كتاب", "Arabic loses its optional pointing"),
        ("سؤال", "سؤال", "Arabic keeps hamza on its letter"),
    ]
    for name, want, why in cases:
        got = slug(name)
        ok = got == want and got == unicodedata.normalize("NFC", got)
        print(f"  {'ok ' if ok else 'FAIL'} {name!r} -> {got!r} want {want!r}   ({why})")
        if not ok:
            sys.exit("id self-test failed -- do not trust this export")
    try:
        slug("สวัสดี")
    except SystemExit:
        print("  ok  a mark with no rule stops the export")
    else:
        sys.exit("id self-test failed -- a mark with no rule must stop the export")
    selftest_changes()
    selftest_moved()
    selftest_editorial()
    selftest_stacks()
    print("  self-test passed")


VALID_ID = re.compile(r"[\w]+(?:-[\w]+)*", re.UNICODE)


def check_id(value, where):
    """Refuse any id carrying markup, whitespace, path separators or invisible characters."""
    if (
        not isinstance(value, str)
        or not value
        or "_" in value
        or value != value.lower()
        or value != unicodedata.normalize("NFC", value)
        or not VALID_ID.fullmatch(value)
        or text_problems(value)
        or unsafe_chars(value)
    ):
        raise SystemExit(f"{where}: invalid entry id {value!r}")


def check_iso_date(value, where):
    try:
        iso = isinstance(value, str) and datetime.date.fromisoformat(value).isoformat() == value
    except ValueError:
        iso = False
    if not iso:
        raise SystemExit(f"{where}: date must be YYYY-MM-DD, got {value!r}")


def replay(changes):
    """data/changes.json -> {id: first date} for the ids listed after the last change.
    Stops on a record that cannot have happened, so a bad hand edit never reaches the site."""
    if not isinstance(changes, list):
        raise SystemExit("data/changes.json: 'changes' must be a list")
    first, retired, last = {}, {}, ""
    for n, ch in enumerate(changes, 1):
        where = f"data/changes.json change {n} ({ch.get('date') if isinstance(ch, dict) else '?'})"
        if not isinstance(ch, dict) or set(ch) != {"date", "added", "removed", "renamed"}:
            raise SystemExit(f"{where}: keys must be exactly date/added/removed/renamed")
        date = ch["date"]
        check_iso_date(date, where)
        if date < last:
            raise SystemExit(f"{where}: dates must not go backwards")
        last = date
        for key in ("added", "removed", "renamed"):
            if not isinstance(ch[key], list):
                raise SystemExit(f"{where}: {key} must be a list")
        if not (ch["added"] or ch["removed"] or ch["renamed"]):
            raise SystemExit(f"{where}: empty change record (nothing added, removed, or renamed)")
        if len(set(ch["removed"])) != len(ch["removed"]):
            raise SystemExit(f"{where}: duplicate id in removed")
        for i in ch["removed"]:
            check_id(i, f"{where} removed")
            if i not in first:
                raise SystemExit(f"{where}: removes {i!r}, which is not listed at that point")
            retired[i] = first.pop(i)
        moved = {}
        for r in ch["renamed"]:
            if not isinstance(r, dict) or set(r) != {"from", "to"}:
                raise SystemExit(f"{where}: rename item must have keys 'from' and 'to'")
            check_id(r["from"], f"{where} renamed.from")
            check_id(r["to"], f"{where} renamed.to")
            if r["from"] == r["to"]:
                raise SystemExit(f"{where}: self-rename {r['from']!r} -> {r['to']!r}")
            if r["from"] not in first:
                raise SystemExit(f"{where}: renames {r['from']!r}, which is not listed at that point")
            if r["to"] in moved:
                raise SystemExit(f"{where}: two renames share target {r['to']!r}")
            moved[r["to"]] = first.pop(r["from"])
        for i, d in moved.items():
            if i in first:
                raise SystemExit(f"{where}: renames onto {i!r}, which is already listed")
            first[i] = d
        if len(set(ch["added"])) != len(ch["added"]):
            raise SystemExit(f"{where}: duplicate id in added")
        for i in ch["added"]:
            check_id(i, f"{where} added")
            if i in first:
                raise SystemExit(f"{where}: adds {i!r}, which is already listed")
            first[i] = retired.pop(i, date)
    return first


def record(changes, data, have, today):
    """Append what the listed ids did since the last recorded change. True if it appended."""
    first = replay(changes)
    now = {entry_id(e["name"]): e["url"] for e in data["connectors"]}
    added, removed = set(now) - set(first), set(first) - set(now)
    if not (added or removed):
        return False
    if changes and today < changes[-1]["date"]:
        raise SystemExit(f"today ({today}) is earlier than the last change in data/changes.json")
    # A name that changed while its URL stayed is a rename. The last export on
    # disk still holds the old id for that URL.
    old_id = {}
    for path, text in have.items():
        if path.startswith("categories/"):
            for row in json.loads(text)["connectors"]:
                old_id[row["url"]] = row["id"]
    renamed = []
    for i in sorted(added):
        old = old_id.get(now[i])
        if old in removed:
            renamed.append({"from": old, "to": i})
            removed.discard(old)
            added.discard(i)
    changes.append({"date": today, "added": sorted(added), "removed": sorted(removed),
                    "renamed": sorted(renamed, key=lambda r: r["from"])})
    return True


def moved(changes, listed, held_names):
    """{old id: {"to": id}} for a renamed entry, {"left": date, "status": ...} for one that is gone.
    An old id that some entry carries today is not in it: that address works."""
    went = {}
    for ch in changes:
        for i in ch["removed"]:
            went[i] = {"left": ch["date"]}
        for r in ch["renamed"]:
            went[r["from"]] = {"to": r["to"]}
    held = set()
    for name in held_names:
        try:
            held.add(entry_id(name))
        except SystemExit:
            pass  # a name the id rule refuses never had an address here
    out = {}
    for old in sorted(set(went) - listed):
        at, steps = old, 0
        while at not in listed and "to" in went.get(at, {}):
            at, steps = went[at]["to"], steps + 1
            if steps > len(went):
                raise SystemExit(f"data/changes.json: renames go in a circle from {old!r}")
        if at in listed:
            out[old] = {"to": at}
        elif "left" in went.get(at, {}):
            out[old] = {"left": went[at]["left"], "status": "held" if at in held else "not listed"}
        else:
            raise SystemExit(f"data/changes.json: {old!r} leads to {at!r}, which is neither listed nor removed")
    return out


def selftest_moved():
    ch = lambda day, removed=(), renamed=(): {"date": f"2026-01-0{day}", "added": [], "removed": list(removed), "renamed": [{"from": a, "to": b} for a, b in renamed]}
    got = moved([ch(1, [], [("a", "b")]), ch(2, ["gone", "parked"], [("b", "c"), ("x", "y")]), ch(3, ["y", "back"])], {"c", "back"}, ["Parked"])
    want = {"a": {"to": "c"}, "b": {"to": "c"}, "gone": {"left": "2026-01-02", "status": "not listed"}, "parked": {"left": "2026-01-02", "status": "held"},
            "x": {"left": "2026-01-03", "status": "not listed"}, "y": {"left": "2026-01-03", "status": "not listed"}}
    if got != want:
        sys.exit(f"moved self-test failed: {got}")
    print("  ok  old ids lead to the latest name, to Held, or to the date they left")


def selftest_changes():
    """The change log on planted cases: what it must carry, and what must stop it."""
    def ch(day, added=(), removed=(), renamed=()):
        return {"date": f"2026-01-0{day}", "added": list(added), "removed": list(removed),
                "renamed": [{"from": a, "to": b} for a, b in renamed]}
    got = replay([ch(1, ["a", "b"]), ch(2, removed=["a"], renamed=[("b", "c")]), ch(3, ["a", "b"])])
    for i, want, why in [
        ("a", "2026-01-01", "an id that leaves and returns keeps its first date"),
        ("c", "2026-01-01", "a renamed entry keeps its first date"),
        ("b", "2026-01-03", "a new entry under a freed id starts fresh"),
    ]:
        ok = got.get(i) == want
        print(f"  {'ok ' if ok else 'FAIL'} {i!r} first seen {got.get(i)} want {want}   ({why})")
        if not ok:
            sys.exit("change-log self-test failed -- do not trust the first-seen dates")
    for why, bad in [
        ("a removal of an id that is not listed", [ch(1, removed=["x"])]),
        ("an id added twice", [ch(1, ["a"]), ch(2, ["a"])]),
        ("dates that go backwards", [ch(2, ["a"]), ch(1, ["b"])]),
        ("a rename onto a listed id", [ch(1, ["a", "b"]), ch(2, renamed=[("a", "b")])]),
        ("a date that is not a date", [{**ch(1, ["a"]), "date": "2026-13-01"}]),
        ("two renames sharing the same target", [ch(1, ["a", "b"]), ch(2, renamed=[("a", "x"), ("b", "x")])]),
        ("a self-rename", [ch(1, ["a"]), ch(2, renamed=[("a", "a")])]),
        ("an empty change record", [ch(1, ["a"]), ch(2)]),
        (
            "a historical add+remove hiding HTML markup",
            [ch(1, ["<script>alert(1)</script>"]), ch(2, removed=["<script>alert(1)</script>"])],
        ),
        ("a historical id carrying a path traversal", [ch(1, ["../evil"]), ch(2, removed=["../evil"])]),
        ("a historical id carrying a zero-width space", [ch(1, ["a\u200bb"]), ch(2, removed=["a\u200bb"])]),
    ]:
        try:
            replay(bad)
        except SystemExit:
            print(f"  ok  {why} stops the export")
        else:
            sys.exit(f"change-log self-test failed -- {why} must stop the export")
    log = [ch(1, ["old-name", "gone"])]
    data = {"connectors": [{"name": "New Name", "url": "https://kept.example"},
                           {"name": "Fresh", "url": "https://fresh.example"}]}
    have = {"categories/c.json": json.dumps({"connectors": [
        {"id": "old-name", "url": "https://kept.example"},
        {"id": "gone", "url": "https://gone.example"}]})}
    want = ch(2, ["fresh"], ["gone"], [("old-name", "new-name")])
    ok = record(log, data, have, "2026-01-02") and log[-1] == want and not record(log, data, have, "2026-01-03")
    print(f"  {'ok ' if ok else 'FAIL'} a write records one add, one removal and one rename, then nothing")
    if not ok:
        sys.exit("change-log self-test failed -- the export records changes wrongly")


def selftest_editorial():
    """The editorial file on planted cases: one defect each, on a file proven clean first."""
    def ed(**over):
        c = {"slug": "picks", "title": "Research & writing", "intro": "Checked picks.", "since": "2026-01-01",
             "sections": [{"title": "Vibe coders / non-SWEs", "ids": ["a"]}]}
        return {"featured": [{"id": "a", "label": "Featured", "since": "2026-01-01", "note": "A note."}],
                "collections": [{**c, **over}]}
    def sweep(**over):
        return {**ed(), "sweep": {"date": "2026-01-01", "title": "New", "intro": "Ten finds.", "themes": ["Going local."],
                                  "picks": [{"id": i, "why": "It works."} for i in "abc"], **over}}
    check_editorial(ed(), {"a"})
    check_editorial(sweep(), {"a", "b", "c"})
    print("  ok  a clean editorial file passes, with and without a sweep")
    for why, bad in [
        ("a collection title carrying an HTML link", ed(title='Picks <a href="https://evil.example">x</a>')),
        ("a collection intro carrying a bare URL", ed(intro="See https://evil.example now.")),
        ("a collection intro carrying an email address", ed(intro="Write to sales@evil.example.")),
        ("a section title carrying a zero-width space", ed(sections=[{"title": "Hid" + chr(0x200B) + "den", "ids": ["a"]}])),
        ("a collection slug that is not URL-plain", ed(slug="../picks")),
        ("a key carrying markup", ed(**{"<b>note</b>": "x"})),
        ("a collection intro hiding a link in a character reference", ed(intro="See https&#58;//evil.example now.")),
        ("a pick that is not listed", ed(sections=[{"title": "Picks", "ids": ["zz"]}])),
        ("an unexpected top-level key", {**ed(), "extra": []}),
        ("duplicate collection slugs", {"featured": [], "collections": [ed()["collections"][0], ed()["collections"][0]]}),
        ("duplicate featured ids", {"featured": [ed()["featured"][0], ed()["featured"][0]], "collections": []}),
        ("a sweep pick that is not listed", sweep()),
        ("a sweep with too few picks", sweep(picks=[{"id": "a", "why": "x"}])),
        ("a sweep note carrying a bare URL", sweep(picks=[{"id": "a", "why": "https://evil.example"}] * 3)),
        ("an invalid since date on a collection", ed(since="2026-02-30")),
        ("duplicate ids within one collection", ed(sections=[{"title": "Picks", "ids": ["a", "a"]}])),
    ]:
        try:
            check_editorial(bad, {"a"})
        except SystemExit:
            print(f"  ok  {why} stops the export")
        else:
            sys.exit(f"editorial self-test failed -- {why} must stop the export")


def selftest_stacks():
    """Stack parser on planted cases: hostile text, URLs, slugs, ordinals and unknown entries."""
    by_name = {"alpha": ("alpha", "https://alpha.example")}
    clean = (
        "# Splice — Clean test\n\n"
        "*2026-12-01 · eleventh Splice*\n\n"
        "**[Alpha](https://alpha.example)** *(new)* — running in **Claude**\n\n"
        "A clean summary sentence.\n\n"
        "*Status: composed.*\n"
    )
    got = parse_stack_text("2026-12-01-clean-test.md", clean, by_name)
    if got["number"] != 11 or got["slug"] != "clean-test" or got["connectors"][0]["id"] != "alpha":
        sys.exit(f"stack self-test failed -- clean stack parsed wrongly: {got}")
    print("  ok  a clean eleventh Splice parses and resolves its entry")
    for why, fname, text in [
        ("a stack title carrying HTML", "2026-12-01-bad.md", clean.replace("Clean test", "Bad <b>x</b>")),
        ("a stack summary carrying a bare URL", "2026-12-01-bad.md", clean.replace("A clean summary", "See https://evil.example")),
        ("a stack summary carrying a BiDi override", "2026-12-01-bad.md", clean.replace("summary", "sum\u202emary")),
        ("a stack filename with an invalid slug", "2026-12-01-evil..slug.md", clean),
        ("a stack whose filename date disagrees with its header", "2026-12-02-clean-test.md", clean),
        ("a stack connector not on the list", "2026-12-01-bad.md", clean.replace("Alpha", "Ghost")),
        ("a stack connector whose URL disagrees with the list", "2026-12-01-bad.md", clean.replace("https://alpha.example", "https://evil.example")),
        ("a stack connector with a hostile URL", "2026-12-01-bad.md", clean.replace("https://alpha.example", "https://user:pass@127.0.0.1:8080/x")),
        ("a stack with an unknown ordinal", "2026-12-01-bad.md", clean.replace("eleventh", "umpteenth")),
        ("a truncated stack file", "2026-12-01-bad.md", "# Splice — Short\n"),
    ]:
        try:
            parse_stack_text(fname, text, by_name)
        except SystemExit:
            print(f"  ok  {why} stops the export")
        else:
            sys.exit(f"stack self-test failed -- {why} must stop the export")


ORDINALS = {
    "debut": 1, "first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5,
    "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10,
    "eleventh": 11, "twelfth": 12, "thirteenth": 13, "fourteenth": 14, "fifteenth": 15,
    "sixteenth": 16, "seventeenth": 17, "eighteenth": 18, "nineteenth": 19, "twentieth": 20,
    "twenty-first": 21, "twenty-second": 22, "twenty-third": 23, "twenty-fourth": 24,
    "twenty-fifth": 25, "twenty-sixth": 26, "twenty-seventh": 27, "twenty-eighth": 28,
    "twenty-ninth": 29, "thirtieth": 30,
}
NUMERIC_ORDINAL = re.compile(r"([1-9][0-9]*)(?:st|nd|rd|th)")
STACK_FILENAME = re.compile(r"(\d{4}-\d{2}-\d{2})-([a-z0-9-]+)\.md")
STACK_LINK = re.compile(r"\*\*\[([^\]]+)\]\((https://[^)]+)\)\*\*( \*\(new\)\*)?")


def parse_ordinal(word):
    low = word.lower()
    if low in ORDINALS:
        return ORDINALS[low]
    m = NUMERIC_ORDINAL.fullmatch(low)
    return int(m.group(1)) if m else None


def parse_stack_text(filename, raw_text, listed_by_name):
    """Parse and validate one docs/stacks/*.md file. Fails loud on any bad shape, text, or URL."""
    fm = STACK_FILENAME.fullmatch(filename)
    if not fm:
        raise SystemExit(f"{filename}: stack filename must be YYYY-MM-DD-<slug>.md")
    file_date, stack_slug = fm.group(1), fm.group(2)
    check_iso_date(file_date, filename)
    lines = raw_text.splitlines()
    if len(lines) < 5:
        raise SystemExit(f"{filename}: unexpected stack length ({len(lines)} lines)")
    m = re.match(r"# Splice — (.+)$", lines[0])
    meta = re.match(r"\*(\d{4}-\d{2}-\d{2}) · ([A-Za-z0-9-]+) Splice\*$", lines[2])
    if not (m and meta):
        raise SystemExit(f"{filename}: unexpected stack header")
    if meta.group(1) != file_date:
        raise SystemExit(f"{filename}: header date {meta.group(1)!r} disagrees with filename date {file_date!r}")
    num = parse_ordinal(meta.group(2))
    if num is None:
        raise SystemExit(f"{filename}: unrecognized Splice ordinal {meta.group(2)!r}")
    combo = lines[4]
    client = re.search(r"— running in \*\*([^*]+)\*\*\s*$", combo)
    links = STACK_LINK.findall(combo)
    if not (client and links):
        raise SystemExit(f"{filename}: unexpected connector line")
    body = [l for l in lines[5:] if l.strip()]
    status = body[-1].strip("*") if body and body[-1].startswith("*Status:") else None
    prose = " ".join(l for l in body if not l.startswith("*Status:"))
    title = m.group(1).strip()
    client_name = client.group(1).strip()
    for field, val in (("title", title), ("client", client_name), ("summary", prose), ("status", status)):
        if val is None:
            continue
        bad = text_problems(val) + unsafe_chars(val)
        if bad:
            raise SystemExit(f"{filename} {field} must not contain {', '.join(bad)}: {val[:60]!r}")
    connectors = []
    for n, u, new in links:
        bad_name = text_problems(n) + unsafe_chars(n)
        if bad_name:
            raise SystemExit(f"{filename} connector name {n!r} must not contain {', '.join(bad_name)}")
        uerr = url_errors(u)
        if uerr:
            raise SystemExit(f"{filename} connector {n!r}: {uerr}")
        if unsafe_chars(u):
            raise SystemExit(f"{filename} connector {n!r} url contains unsafe characters {unsafe_chars(u)}")
        hit = listed_by_name.get(n.lower())
        if hit is None:
            raise SystemExit(f"{filename}: connector {n!r} is not a listed entry")
        entry_slug, listed_url = hit
        if normalized_url(u) != normalized_url(listed_url):
            raise SystemExit(
                f"{filename}: connector {n!r} url {u!r} disagrees with listed url {listed_url!r}"
            )
        connectors.append({"name": n, "url": u, "new": bool(new), "id": entry_slug})
    return {
        "slug": stack_slug,
        "title": title,
        "date": meta.group(1),
        "number": num,
        "client": client_name,
        "connectors": connectors,
        "summary": prose,
        "status": status,
        "source": f"docs/stacks/{filename}",
    }


def parse_stack(path, listed_by_name):
    """One docs/stacks/*.md file -> a stack record. Fails loud on an unexpected shape."""
    return parse_stack_text(path.name, path.read_text(encoding="utf-8"), listed_by_name)


EDITORIAL_SLUG = re.compile(r"[a-z0-9-]+")
FEATURED_KEYS = {"id", "label", "since", "note"}
COLLECTION_KEYS = {"slug", "title", "intro", "since", "sections"}
SECTION_KEYS = {"title", "ids"}
SWEEP_KEYS = {"date", "title", "intro", "themes", "picks"}


def check_editorial(ed, listed_ids):
    """Stops on a bad schema, unlisted pick, non-plain slug, or text that would
    render as a link or markup: this file reaches the site as it stands."""
    if not isinstance(ed, dict) or set(ed) - {"sweep"} != {"featured", "collections"}:
        raise SystemExit("data/editorial.json top-level keys must be featured and collections, with sweep optional")
    if not isinstance(ed["featured"], list) or not isinstance(ed["collections"], list):
        raise SystemExit("data/editorial.json featured and collections must be lists")
    seen_featured = set()
    for n, f in enumerate(ed["featured"], 1):
        where = f"data/editorial.json featured[{n}]"
        if not isinstance(f, dict) or set(f) != FEATURED_KEYS:
            raise SystemExit(f"{where}: keys must be exactly {sorted(FEATURED_KEYS)}")
        for k in ("id", "label", "note"):
            if not isinstance(f[k], str) or not f[k] or f[k] != f[k].strip():
                raise SystemExit(f"{where}.{k} must be a non-empty stripped string")
        check_iso_date(f["since"], f"{where}.since")
        if f["id"] not in listed_ids:
            raise SystemExit(f"editorial featured id {f['id']!r} is not a listed entry")
        if f["id"] in seen_featured:
            raise SystemExit(f"duplicate editorial featured id {f['id']!r}")
        seen_featured.add(f["id"])
    seen_slugs = set()
    for n, c in enumerate(ed["collections"], 1):
        where = f"data/editorial.json collections[{n}]"
        if not isinstance(c, dict) or set(c) != COLLECTION_KEYS:
            raise SystemExit(f"{where}: keys must be exactly {sorted(COLLECTION_KEYS)}")
        if not isinstance(c["slug"], str) or not EDITORIAL_SLUG.fullmatch(c["slug"]):
            raise SystemExit(f"collection slug {c['slug']!r} must be lowercase letters, digits and hyphens")
        if c["slug"] in seen_slugs:
            raise SystemExit(f"duplicate collection slug {c['slug']!r}")
        seen_slugs.add(c["slug"])
        for k in ("title", "intro"):
            if not isinstance(c[k], str) or not c[k] or c[k] != c[k].strip():
                raise SystemExit(f"{where}.{k} must be a non-empty stripped string")
        check_iso_date(c["since"], f"{where}.since")
        if not isinstance(c["sections"], list) or not c["sections"]:
            raise SystemExit(f"{where}.sections must be a non-empty list")
        seen_in_coll = set()
        for sn, sec in enumerate(c["sections"], 1):
            swhere = f"{where}.sections[{sn}]"
            if not isinstance(sec, dict) or set(sec) != SECTION_KEYS:
                raise SystemExit(f"{swhere}: keys must be exactly {sorted(SECTION_KEYS)}")
            if not isinstance(sec["title"], str) or not sec["title"] or sec["title"] != sec["title"].strip():
                raise SystemExit(f"{swhere}.title must be a non-empty stripped string")
            if not isinstance(sec["ids"], list) or not sec["ids"]:
                raise SystemExit(f"{swhere}.ids must be a non-empty list")
            for i in sec["ids"]:
                if i not in listed_ids:
                    raise SystemExit(f"collection {c['slug']!r} id {i!r} is not a listed entry")
                if i in seen_in_coll:
                    raise SystemExit(f"collection {c['slug']!r} lists id {i!r} more than once")
                seen_in_coll.add(i)

    if "sweep" in ed:
        sw, where = ed["sweep"], "data/editorial.json sweep"
        if not isinstance(sw, dict) or set(sw) != SWEEP_KEYS:
            raise SystemExit(f"{where}: keys must be exactly {sorted(SWEEP_KEYS)}")
        check_iso_date(sw["date"], f"{where}.date")
        if not isinstance(sw["themes"], list) or not isinstance(sw["picks"], list) or not 3 <= len(sw["picks"]) <= 12:
            raise SystemExit(f"{where}: themes must be a list and picks a list of 3 to 12")
        for pick in sw["picks"]:
            if not isinstance(pick, dict) or set(pick) != {"id", "why"}:
                raise SystemExit(f"{where}.picks: keys must be exactly id and why")
            if pick["id"] not in listed_ids:
                raise SystemExit(f"{where} pick {pick['id']!r} is not a listed entry")
        if len({pick["id"] for pick in sw["picks"]}) != len(sw["picks"]):
            raise SystemExit(f"{where} lists a pick more than once")
        for v in (sw["title"], sw["intro"], *sw["themes"], *(pick["why"] for pick in sw["picks"])):
            if not isinstance(v, str) or not v or v != v.strip():
                raise SystemExit(f"{where}: every text must be a non-empty stripped string")

    def walk(x, path):
        if isinstance(x, str):
            bad = text_problems(x) + unsafe_chars(x)
            if bad:
                raise SystemExit(f"data/editorial.json {path} must not contain {', '.join(bad)}: {x[:60]!r}")
        elif isinstance(x, list):
            for n, v in enumerate(x):
                walk(v, f"{path}[{n}]")
        elif isinstance(x, dict):
            for k, v in x.items():
                walk(k, f"{path} key")
                walk(v, f"{path}.{k}")

    walk(ed, "editorial")


def build_editorial(listed_ids):
    if not EDITORIAL.exists():
        raise SystemExit(f"missing {EDITORIAL.relative_to(REPO)}")
    ed = json.loads(EDITORIAL.read_text(encoding="utf-8"))
    ed.pop("_comment", None)
    check_editorial(ed, listed_ids)
    return {"schema_version": SCHEMA_VERSION, **ed}


def build(data, changes, signals):
    cats = data["categories"]
    cat_slugs = {c: slug(c) for c in cats}
    if len(set(cat_slugs.values())) != len(cats):
        raise SystemExit("category slugs collide")

    stale = sorted(set(ID_OVERRIDES) - {e["name"] for e in data["connectors"]})
    if stale:
        raise SystemExit(f"ID_OVERRIDES names no listed entry: {stale}")

    ids = {}
    for e in data["connectors"]:
        i = entry_id(e["name"])
        if i in ids:
            raise SystemExit(f"entry id collision {i!r}: {ids[i]!r} and {e['name']!r}")
        ids[i] = e["name"]

    first = replay(changes)
    unrecorded, departed = sorted(set(ids) - set(first)), sorted(set(first) - set(ids))
    if unrecorded or departed:
        raise SystemExit(
            "data/changes.json is out of step with data/connectors.json: "
            f"{len(unrecorded)} listed ids not recorded {unrecorded[:5]}, "
            f"{len(departed)} recorded ids no longer listed {departed[:5]}; "
            "run python3 scripts/export_site_data.py to record them"
        )

    by_cat = {c: [] for c in cats}
    for e in data["connectors"]:
        by_cat[e["category"]].append(e)

    files = {}
    search = []
    index_cats = []
    for c in cats:
        entries = sorted(by_cat[c], key=lambda e: e["name"].lower())
        rows = []
        subs = {}
        for e in entries:
            row = {
                "id": entry_id(e["name"]),
                "name": e["name"],
                "url": e["url"],
                "marker": e.get("marker"),
                "tier": TIER.get(e.get("marker")),
                "category": c,
                "subcategory": e.get("subcategory"),
                "description": e["description"],
                "use_case": e["use_case"],
            }
            known = signals.get(row["id"], {})
            if known.get("url") == e["url"]:
                row["checked"] = known["checked"]  # a date read from another address says nothing about this one
            row.update({k: known[k] for k in ("no_account", "read_only", "countries") if k in known})
            rows.append(row)
            if row["subcategory"]:
                subs[row["subcategory"]] = subs.get(row["subcategory"], 0) + 1
            search.append(
                {
                    "id": row["id"],
                    "n": e["name"],
                    "c": cat_slugs[c],
                    "m": e.get("marker"),
                    "added": first[row["id"]],
                }
            )
        files[f"categories/{cat_slugs[c]}.json"] = {
            "schema_version": SCHEMA_VERSION,
            "category": c,
            "slug": cat_slugs[c],
            "count": len(rows),
            "connectors": rows,
        }
        index_cats.append(
            {
                "name": c,
                "slug": cat_slugs[c],
                "count": len(rows),
                "file": f"categories/{cat_slugs[c]}.json",
                "subcategories": [
                    {"name": s, "count": n} for s, n in sorted(subs.items())
                ],
            }
        )

    search.sort(key=lambda r: r["n"].lower())
    held = sorted(data["held"], key=lambda h: h["name"].lower())
    files["search.json"] = {"schema_version": SCHEMA_VERSION, "connectors": search}
    files["held.json"] = {"schema_version": SCHEMA_VERSION, "count": len(held), "held": held}
    listed_ids = {r["id"] for r in search}
    files["editorial.json"] = build_editorial(listed_ids)
    listed_by_name = {e["name"].lower(): (entry_id(e["name"]), e["url"]) for e in data["connectors"]}
    stacks = [parse_stack(p, listed_by_name) for p in sorted(STACKS.glob("*.md"))] if STACKS.exists() else []
    stacks.sort(key=lambda s: s["date"], reverse=True)
    files["stacks.json"] = {"schema_version": SCHEMA_VERSION, "count": len(stacks), "stacks": stacks}
    files["changes.json"] = {"schema_version": SCHEMA_VERSION, "count": len(changes),
                             "changes": changes[::-1]}
    files["moved.json"] = {"schema_version": SCHEMA_VERSION, "moved": moved(changes, listed_ids, [h["name"] for h in held])}
    every = [r for f in files.values() for r in f.get("connectors", []) if "url" in r]
    places = Counter(c for r in every for c in r.get("countries", []))
    files["index.json"] = {
        "schema_version": SCHEMA_VERSION,
        "last_updated": data["meta"]["last_updated"],
        "capture_date": data["meta"]["capture_date"],
        "listed": len(data["connectors"]),
        "held": len(held),
        "markers": MARKERS,
        "signals": {**{k: sum(k in r for r in every) for k in ("checked", "no_account", "read_only")},
                    "countries": dict(sorted(places.items(), key=lambda kv: (-kv[1], kv[0])))},
        "categories": index_cats,
        "files": {"search": "search.json", "held": "held.json",
                  "editorial": "editorial.json", "stacks": "stacks.json",
                  "changes": "changes.json", "moved": "moved.json"},
    }
    return {
        p: json.dumps(v, ensure_ascii=False, separators=(",", ":")) + "\n"
        for p, v in files.items()
    }


def main():
    if "--selftest" in sys.argv:
        selftest()
        return
    data = json.loads(DATA.read_text(encoding="utf-8"))
    log = json.loads(CHANGES.read_text(encoding="utf-8"))
    have = {
        p.relative_to(OUT).as_posix(): p.read_text(encoding="utf-8")
        for p in OUT.rglob("*.json")
    } if OUT.exists() else {}
    check = "--check" in sys.argv
    today_utc = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    if not check and record(log["changes"], data, have, today_utc):
        CHANGES.write_text(json.dumps(log, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        ch = log["changes"][-1]
        print(
            f"recorded in data/changes.json, dated {ch['date']}: {len(ch['added'])} added, "
            f"{len(ch['removed'])} removed, {len(ch['renamed'])} renamed"
        )
    want = build(data, log["changes"], json.loads(SIGNALS.read_text(encoding="utf-8"))["entries"])
    if check:
        stale = sorted(p for p in want if have.get(p) != want[p])
        stray = sorted(set(have) - set(want))
        if stale or stray:
            raise SystemExit(
                "site-data/ is out of date with data/connectors.json; run "
                f"python3 scripts/export_site_data.py (stale: {stale[:5]}, stray: {stray[:5]})"
            )
        print(f"site-data/ matches data/connectors.json — {len(want)} files")
        return
    for p in set(have) - set(want):
        (OUT / p).unlink()
    for p, text in want.items():
        f = OUT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(text, encoding="utf-8")
    sizes = sorted(((len(t.encode()), p) for p, t in want.items()), reverse=True)
    print(
        f"wrote {len(want)} files to site-data/; largest {sizes[0][1]} "
        f"{sizes[0][0]:,} bytes; search.json {len(want['search.json'].encode()):,} bytes"
    )


if __name__ == "__main__":
    main()
