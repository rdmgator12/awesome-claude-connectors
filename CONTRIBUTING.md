# Contributing

This list tracks every connector in Anthropic's official Connectors Directory. Contributions welcome.

> This is an independent, community-maintained project. Not affiliated with, endorsed by, or sponsored by Anthropic PBC.

## How This Repo Works (Data-First)

`data/connectors.json` is the source of truth. `README.md` (the front page and category index), `HELD.md` and the pages under `categories/` are generated from it -- don't hand-edit any of them; CI rejects any generated file that doesn't match the data (`generated-in-sync` job). A category has one page, `categories/<category>.md`, holding its entries. A category with subcategories is split: that page becomes a short index of its subcategories, and each subcategory's entries go on a page of their own, `categories/<category>.<subcategory>.md`. The entries moved to per-category pages in September 2026 because GitHub stops rendering a markdown file at about 512 KB; the generator fails any page over 500,000 bytes and says which split would fix it.

To add or change an entry:

1. Edit `data/connectors.json` (add the entry object anywhere -- sorting is automatic). Ten categories are divided into subcategories (Data and Analytics, Design and Creative, Development Tools, Finance and Trading, Legal, Lifestyle and Local, Marketing and Sales, Productivity, Social Media and Influencer Marketing, Travel): an entry in one of them also needs a `subcategory` set to one of the subcategories listed on that category's page. The generator rejects a category that is only partly subcategorized, and a heading that is not in `SUBCATEGORIES` in `scripts/generate_readme.py`: a new heading is a maintainer change, made apart from the data.
2. Run `python3 scripts/generate_readme.py` and `python3 scripts/export_site_data.py` (stdlib only, no dependencies).
3. Commit `data/connectors.json`, `README.md`, `HELD.md`, `categories/` and `site-data/` together, with `data/changes.json` when the export run changed it.

`site-data/` is the website's read-only feed: small JSON files (an index, a name search file, one file per category, the held rows) with a stable id per entry, derived from the same data; CI rejects it when stale, like the README. The export also keeps `data/changes.json`, the dated record of which entry ids joined or left the list: when a run finds an entry added, removed or renamed, it appends a change dated that day. The feed's first-seen dates (`added` in `site-data/search.json`) and `site-data/changes.json` are built from that record. It can be corrected by hand, and the export refuses a record that does not match the data. The generator validates the data before writing: duplicate names (case-insensitive), duplicate URLs, unknown categories, entry format, and terminal punctuation all fail loud with the offending entry named. It also refuses anything in an entry's text that would render as a link or markup (a description is prose; the entry's one link is its `url`), hidden or bidirectional-control characters anywhere in the data, and a `url` whose host carries credentials, a port, an IP address or punycode. `python3 scripts/name_url_check.py` fails on a URL that looks like a misspelling of its entry's name until a person has opened the site and recorded what it says. See [SECURITY.md](SECURITY.md) for how to report a link that has gone bad. `data/signals.json` holds what is known about an entry beyond its text (the last date its page was confirmed, no account needed, read-only, countries); `scripts/signals.py` writes it at each sweep, and a contributor never needs to touch it. `python3 scripts/generate_readme.py --check` runs the exact check CI runs; `scripts/lint_category_pages.sh` runs awesome-lint's entry rules over every category page, as CI does.

## What You Can Contribute

### New Connectors
When Anthropic adds new connectors to the directory, submit a PR adding them to `data/connectors.json` with the appropriate category, a description, and a use case.

### Improved Descriptions
If a description or use case is missing detail or could be more helpful, submit a PR with a better one.

### Category Corrections
If a connector is in the wrong category, submit a PR moving it.

### Field Reports
Tested a connector and have real-world notes? Open an issue or PR with one paragraph on what worked, what didn't, what surprised you -- be specific. (The README is generated, so field reports land through the data file; the entry schema grows a field when the first report is accepted.)

## Guidelines

- One PR per change unless closely related.
- Keep descriptions concise -- one sentence for the description, one sentence for the use case.
- The use case is one sentence containing a concrete task or 2--3 comma-separated task fragments a user would actually perform in Claude (e.g. "Comparing carrier rates for a 40-lb package, buying a return label, checking where an order stalled in transit."). It must NOT restate the description -- it adds scenario information the description lacks. No vendor voice ("your"/"our"), no marketing adjectives, and every capability it implies must be stated in the description.
- Provenance markers: **`A`** only for entries built by Anthropic: those the directory feed puts in its `anthropic` tier (the link may lead to a third party's data, as with PubMed or CMS Coverage), and those whose canonical URL is Anthropic-owned (`anthropic.com` / `claude.com` / `github.com/anthropics`) or whose catalog name or feed author self-identifies as Anthropic-built. The names are listed in `ANTHROPIC_BUILT` in `scripts/generate_readme.py` and the generator rejects an `A` on any other entry, so a new one is a maintainer change, made apart from the data; **`C`** for entries carrying the in-app catalog's Community badge, applied from the directory feed's `verified_tier` as read at each sweep (`python3 scripts/feed_diff.py`). The date of that read is `capture_date` in `data/connectors.json`, which the README prints. Captures of the catalog itself are not committed at each sweep; `docs/catalog-snapshots/` keeps the two earlier ones (the in-app export of 2026-08-10 and the feed of 2026-09-06) as history.
- Don't add connectors that aren't in the official Anthropic directory. This list tracks the official directory, not all MCP servers (see [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) for that).
- One kind of directory connector stays off the list on purpose: one whose main job is selling tobacco or nicotine products. The maintainer reviews every such case.
- Alphabetical order within categories is enforced by the generator -- add entries anywhere in `data/connectors.json`.

## Weekly Updates

This list is updated weekly to stay in sync with the official directory. If you notice the directory has added connectors that aren't listed here, please open an issue or PR.

### The two surfaces

Anthropic's catalog lives on two surfaces that don't fully overlap, and this list tracks the **union** of both:

- **Web directory** (claude.com/marketplace/plugins, formerly claude.com/marketplace/connectors and claude.com/connectors) -- a curated subset served alongside non-connector Claude Code plugins, LSPs, and skills, enumerable from `claude.com/sitemap.xml`. Exclude locale-prefixed duplicates when counting. This list still tracks only MCP connectors, not non-connector plugins.
- **In-app catalog** (claude.ai -> Settings -> Connectors) -- the full set, including Community connectors and local desktop extensions that never appear on the web listing. Enumerable since September 2026 through Anthropic's directory feed (`api.anthropic.com/api/directory/servers`, one JSON call, tier + vendor URL per entry); `python3 scripts/feed_diff.py` diffs it and the sitemap against the data and the `feed-diff` workflow files that report as an issue every Friday. The feed's coverage against the app view is still being validated -- treat feed-absence as one surface, not both.

**Removal rule: only remove an entry when it is absent from _both_ surfaces.** Absence from one surface alone is expected and is not evidence of delisting. A removal batch was cancelled in July 2026 for exactly this reason, and three entries were removed in July 2026 only after failing the two-surface test.

Before removing, confirm the slug rather than trusting a 404 -- a wrong slug guess looks identical to a delisting. GitHub MCP (`/connectors/github`), Cortellis (`/connectors/cortellis-regulatory`), and Computer by DevRev (`/connectors/devrev`) have each been mistaken for removals this way. The directory moved under `/marketplace/connectors/` in September 2026 and then under `/marketplace/plugins/` in December 2026 (alongside non-connector plugins; old paths redirect). `feed_diff.py` accepts all three forms, normalizes trailing `-connector` suffixes when matching, splits unmatched slugs into section 8a (`-connector`-suffixed or matching a feed record) and section 8b (other `/marketplace/plugins/` slugs not in the feed), and fails loud if the sitemap yields no slugs at all.

### Naming

The two surfaces disagree on some display names (web directory: PitchBook, Oracle NetSuite, Monday; in-app: PitchBook Premium, NetSuite, monday.com). **This list follows the web directory's name where they differ.** Those are naming drift, not renames -- don't "fix" them, and don't add the in-app variant as a separate entry.

Two unrelated vendors can publish connectors under one name (in December 2026 the catalog held two each of Aura, Dash, Trellis, Consensus, Aurora and Affinity). The list carries one entry per name, so the entry listed first keeps the bare name and a later one is written `Name by Vendor`, with the vendor as the catalog's author field gives it (`Polly by Elucidata`). When the author field only repeats the product's name, the later entry takes its vendor's domain in parentheses instead (`Dash (dash.app)`). `feed_diff.py` tells such a record from the listed entry by the hosts it links (author URL, documentation, endpoint) and reports it in section 1a; once it is listed under either form on its own vendor's URL, the script matches it to that entry.

### Verification

Every entry needs a working vendor URL. A domain returning 200 is not proof of identity -- confirm the page content matches the connector before listing it. If a vendor can't be confirmed, hold the entry rather than shipping a guessed link.

### Held entries

Catalog entries whose vendor URL cannot be confirmed are published in [HELD.md](HELD.md) -- name, catalog description, and the reason held, with no link -- rather than being listed with a guessed or generic link, and rather than being silently omitted. Presence in at least one catalog surface is still required.

If you are the vendor of a held entry, or you know its canonical product page, open an issue or PR with the URL. The entry graduates to its category section once the page content confirms the product. Never point a held entry at a generic directory page as a placeholder -- shared placeholder links fail lint (`double-link`) and tell the reader nothing.

### Splices

Each sweep features a Splice in the README tip: a persona plus a small set of connectors joined for one job, run through Claude Cowork or Claude Code. Composition rule: at least one connector new to the list and at least one proven one (the 2026-08-10 debut used four new entries; that is the exception, not the pattern). Splices are archived in docs/stacks/ (the folder keeps its name from when they were called Connector Snap Stacks); sweep statistics live in docs/CHANGELOG.md. A Splice write-up must not assert outcomes that have not been field-tested -- mark untested Splices as composed, and upgrade them when a Field Report comes in.
