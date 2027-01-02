# Changelog

Counting convention: **listed** = entries in category sections; **held** = rows in Held for Verification; **tracked** = listed + held. Sweep deltas are stated as the net change in listed entries; gross additions are called out separately where they differ (renames and variant merges make a naive name-diff overcount).

## 2027-01-01 — correction: 342 read-only tags come off (30,895 listed; held 810, unchanged)

Data-only change: `data/signals.json` and the website feed built from it. Read-only tags go from 4,251 to 3,909. None is added, and no other field changes.

**Why.** Some tagged connectors can change things, `Inkbox`, `Dibbla` and `OrderPicker` among them. At least 30 were wrong. The other tags come off because the record does not clearly say it of the whole connector: many of those may well be read-only.

**How it was found and checked.** A look at the live site turned up the first one, which the earlier samples had missed. Every tool name on a tagged entry that is not plainly a read was then read: 5,521 names on 1,582 entries by independent readers, and 1,793 more on 896 entries, which the first list had left out, in a second pass that found no further writes. The records of all entries that keep the tag were also searched for a stated action, and the 44 matches were read: none is an action by the connector.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — the read-only rule asks for a claim about the whole connector (30,895 listed; held 810, unchanged)

Tooling change, `scripts/signals.py` only. The data that follows from it is corrected in a separate pull request.

**What was wrong.** The rule accepted any mention of "read-only" and looked for an action word only at the start of a tool name. So a record that calls some of its tools read-only could pass, and so could a tool named `contact_create`. At least 30 connectors that can change something carried the tag.

- The record now has to say it of the whole connector. Wording about one tool, one mode, one plan, or write tools on request turns the tag off.
- An action word at the end of a tool name counts, unless a reading word comes before it (`get_client_update`).
- 41 entries are named in the script as not read-only: 24 that were read and found to write, and 17 whose record does not settle it.
- Seven new planted cases.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — the checks refuse a link to a Cloudflare Access sign-in page (30,895 listed; held 810, unchanged)

Tooling change. `url_errors` in `scripts/generate_readme.py` refuses an address on `cloudflareaccess.com` or under `/cdn-cgi/access/`. Two entries carried one until the fix below: a page check that follows redirects had stored where a private site sends its visitors. The self-test has a planted case, and the message leaves the token out. No generated file changes.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — two links that led to a sign-in page (30,896 → 30,895 listed; held 809 → 810)

Data-only change (no script, workflow or template changes). Both links had been stored as the Cloudflare Access sign-in page the site redirected to, with that page's one-time request token in the address.

- **Re-pointed, 1:** `BOP` moves to `mcp.srct.tw`, its public page, whose title and heading carry the name. The page was read directly on 2027-01-01, and `data/signals.json` has its date.
- **Moved to Held, 1:** `Heren11 MCP`. Its catalog links lead to the volleyball team's own site, which does not mention the connector, and its server address answers only with a sign-in error.

**Also checked.** Every other link in the list was searched for a Cloudflare Access address or a long token in its query: none.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — New this sweep: ten finds (30,896 listed; held 809, unchanged)

Editorial change: a `sweep` block in `data/editorial.json`, for the website. No entry changes.

**The picks:** `Bus Notice`, `Taiwan Dictionary`, `Zürcher Quellensuche`, `sdev.in Indian language tools`, `Pakistan Data Atlas`, `BrailleScore`, `Kamtzan`, `Bird Atlas of Serbia`, `OZ Cut List`, `Paddle the Ohio`.

**How they were chosen.** Claude read all 7,219 entries added on 2027-01-01 in five parts, which gave 40 nominations, and chose ten for doing something specific, across subjects and countries. None is a paid placement, and none has been tested: each reason comes from the connector's catalog record or its own page. A separate reader checked every claim against the records and the products' own pages, and the limits it found missing were added.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — last-checked dates and filter facts for the list (30,896 listed; held 809, unchanged)

Data-only change: `data/signals.json` and the website feed built from it. No entry changes.

- **Last checked:** 29,186 of 30,896 entries carry 2027-01-01. Every listed page was fetched that day, and an entry is dated only when its page answered and named the product (146 of them read by hand or through a fetch service). The other 1,710 blocked the check, did not answer, or answered without the name in a title or heading. They stay listed, with no date.
- **No account needed:** 4,649 entries whose catalog record says so, with no sign in the record that part of it needs one.
- **Read-only:** 4,251 entries whose record says so and whose tool names show no write.
- **Countries:** 5,355 entries that name one to five countries, 79 countries in all.

These are the connectors' own statements, not tests of them, and each count is a floor: many more may qualify without saying so.

**How they were checked.** Independent readers tried to prove samples wrong in three rounds, and each clear miss became a rule with a planted test case. Round one: 9 of 180 tags wrong or doubtful. Round two: 8 of 238. Round three, drawn only from tags the changed rules had added: 2 of 90. Seven doubtful ones stay on purpose: three read-only connectors that charge per lookup, one whose only other tool signs out, and three country tags that rest on thin wording.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — Development Tools and Social Media move to subcategory pages (30,896 listed; held 809, unchanged)

Data-only change. Every Development Tools entry (1,000) and every Social Media and Influencer Marketing entry (917) gets one of the headings added below. Nothing else about any entry changed, which a field-by-field comparison with the previous data confirmed.

- **Development Tools:** App Builders and Hosting (140), Code and Engineering Planning (167), Developer APIs and Utilities (124), Documentation and References (176), Hardware Engineering and Games (86), MCP Servers and Tool Directories (94), Testing and Releases (213).
- **Social Media and Influencer Marketing:** Influencer and Creator Partnerships (97), LinkedIn X and Community Networks (95), Social Inbox and DM Automation (224), Social Metrics and Trend Research (117), Social Post Scheduling and Publishing (248), Social Post Writing and Planning (136).

**How they were sorted.** Ten batches, each read against written definitions and tie-break rules with the entry's description, use case and first tool names. A script checked names, order and headings. Two seeded samples of 45 were then read against the rules by a different reader, who found none of the 90 clearly misplaced. 87 entries fit no heading well and sit in the nearest one. The largest page is now SEO and Web (382 KB).

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — subcategory headings for Development Tools and Social Media (30,896 listed; held 809, unchanged)

Thirteen headings in `SUBCATEGORIES` (`scripts/generate_readme.py`): seven for Development Tools and six for Social Media and Influencer Marketing. CONTRIBUTING and the pull request template now name ten categories with subcategories.

**Why now.** At 437 KB and 432 KB, both pages were close to the 500 KB limit and would have passed it within a sweep or two.

**No entry changes.** No entry uses a new heading yet, so the generated files are byte-identical. The entries move in a separate data pull request.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — last-checked dates, filters and forwarding for old links in the website feed (30,896 listed; held 809, unchanged)

Tooling change. The feed gains fields and one file; nothing existing changes shape, so `schema_version` stays 1. The data arrives in a separate pull request.

- **`scripts/signals.py`** (new) keeps `data/signals.json`, one row per entry. `pages` fetches each listed link and records the date when the page's title, site name or main heading names the product. `facets` reads the directory feed for three facts: works with no account, read-only, and countries the entry names. A missing field means "not stated", never "no".
- **Entries in `site-data/`** may now carry `checked`, `no_account`, `read_only` and `countries`. A date is dropped when the entry's link has changed since.
- **`site-data/moved.json`** (new) says where an old id leads: 281 old ids, of which 94 forward to a new name, 88 are held and 99 are no longer listed.
- **`data/editorial.json`** may hold a `sweep` block: a title, an intro, themes and 3 to 12 picks with a reason each. The export refuses a pick that is not listed.
- CI proves the rules on planted cases and checks the file's shape. It makes no network requests.

**Checked.** All ten checks in `CLAUDE.md` exit 0.

## 2027-01-01 — held entries get their own page (30,896 listed; held 809, unchanged)

Tooling change. The Held for Verification table moves from `README.md` to a generated page, `HELD.md`.

**Why.** The table had grown to 809 rows and made up nearly all of the README's 443 KB, close to the 500 KB limit. The README is now 9.5 KB and links to the page. `HELD.md` is 216 KB: its table is no longer padded into columns, and the padding was most of the size.

- `generate_readme.py` writes and checks `HELD.md` like every other page, and the 500 KB limit covers it.
- All 809 rows are on the new page, compared one by one with the data.
- `README.template.md`, CONTRIBUTING and `CLAUDE.md` name the new page.

**Checked.** All eight checks in `CLAUDE.md` exit 0.

## 2027-01-01 — eleventh Splice: the first useful print (30,896 listed; held 809, unchanged)

A new Splice in the README tip and in `docs/stacks/`. No entry changes: `data/connectors.json` and `data/changes.json` are untouched.

**The Splice.** [The first useful print](stacks/2027-01-01-first-useful-print.md): `Kiln 3D Printing` and `ParaMat3D` (both new in the twelfth sweep) with `Part Dimensions & CAD (Xem Studio)` and `OwlCAD`, running in Claude. A family makes a part that has to fit something real: sourced dimensions from Xem Studio, a checked model from OwlCAD, filament settings and a job check from ParaMat3D, and a print that Kiln starts only after a person approves it. Two new connectors and two proven ones, as the composition rule in CONTRIBUTING asks. Marked composed, not yet field-tested.

**Checked against.** Each step names only what the connector's directory feed record of 2027-01-01 states (`description` and `tool_names`). Kiln's and ParaMat3D's own home pages were read the same day.

**Checked.** All eight checks in `CLAUDE.md` exit 0. `site-data/stacks.json` goes from 10 Splices to 11.

## 2027-01-01 — 17 verified name records, one fixed id, and their 18 entries (30,878 → 30,896 listed; held 809, unchanged)

Maintainer follow-up to the twelfth sweep below, kept apart from the data change because it edits `scripts/`. The records and the entries land together: each check fails on one without the other.

- **`VERIFIED` records, 17** (`scripts/name_url_check.py`, 54 → 71): `UYO eSIM`, `NoWaste MCP`, `Colada Ads`, `Obscure Exhibit`, `Venster`, `SVI Investing`, `Any&All`, `Avantajım Net`, `Hỏi đáp luật`, `Traditional Zürich`, `MDING AI`, `Mini in München`, `뚜띠 (tutti)`, `Cypher AI`, `Habits Shape Life`, `CertIndex` and `Future Micro Mold Lab`. Each record says what the site calls itself, read directly on 2027-01-01.
- **Fixed id, 1** (`ID_OVERRIDES` in `scripts/export_site_data.py`): `Nivadu (නිවාඩු) — Sri Lankan holidays` is `nivadu-sri-lankan-holidays`. The id rule has no case for Sinhala vowel signs and stops rather than guess.
- **Heading retired:** Small Business and Field Operations leaves `SUBCATEGORIES`. No entry has used it since its entries moved to four headings.

**Checked.** All eight checks in `CLAUDE.md` exit 0, and `name_url_check.py` reports 0 unverified and 0 stale.

## 2027-01-01 — twelfth feed-era sweep (23,697 → 30,878 listed; held 650 → 809)

Data-only change (no script, workflow or template changes). Directory feed read on 2027-01-01: 31,702 servers (11 `anthropic`, 30,391 `community`, 1,300 `partner`). Web sitemap read the same day. Supersedes the feed-diff reports #131 and #147.

- **Added, 7,188:** 7,120 new entries and 68 that leave Held, each now with a page that carries its whole name. By category: Productivity 1115, Lifestyle and Local 1066, Finance and Trading 591, Marketing and Sales 476, Design and Creative 441, Travel 317, Data and Analytics 281, Legal 274, SEO and Web 214, Education 206, Social Media and Influencer Marketing 204, Development Tools 172, Jobs 171, Ecommerce and Marketplace Selling 160, Communication 158, Entertainment 133, Market Data and Investment Research 120, AI and ML 118, CMS and Web Building 110, Security 106, Ticketing and Events 102, Government and Nonprofit 100, Healthcare and Life Sciences 94, Cloud and Infrastructure 87, Project Management 78, Customer Support 77, Documents and Files 70, Research and Academic 53, Observability and Monitoring 32, Calendar and Scheduling 28, Automation and Integration 25, Desktop Automation 7, SAP 2.
- **New held rows, 227:** no page found that names the product, or a page shared with a sibling.
- **Removed, 7**, each absent from the feed and the sitemap with a 404 directory page: `Command Mail`, `Eroya Financial Data`, `EXANTE`, `Hook & Cliff`, `Prosta`, `Transcribe.solutions`, `Unsplash`.
- **Renamed in place, 7**, same vendor and endpoint: `Hirevelle` is now `Hovictor`; `RankPilot` is now `SEO Audit by RankPilot`; `SynchGTM` is now `Synch Sales Coach`; `Troubadour` is now `Troubadour for Investors`; `V by Village Endurance` is now `V by Village Endurance: Race Finder and Training Plans`; `POMA Grill` is now `POMA index4.ai`; `Chime Scheduler: LinkedIn Post & Social Media Scheduler` is now `Chime Scheduler: LinkedIn Post & Social Media Scheduler, Planner & Content Calendar`.
- **Tier, 2:** `auxi` and `Paycor WISE Assistant` move from Community to partner.
- **Web-address names, 3**, listed under the catalog's author name: `PropUp LLC`, `CONSOLIDARE CONTINUUM S.R.L.` and `Seencio`.
- **Left for a maintainer follow-up, 18:** 17 names close to a misspelling of their own domain, which need a `VERIFIED` record, and one Sinhala-script name that needs a fixed id.
- **Left out, 2:** a vape retailer's law and tax lookup, under the tobacco and nicotine rule, and a Brazilian condominium app whose name a commit check reads as a clinician's.

**How links were checked.** About 8,000 vendor pages were fetched directly, then 3,346 alternate pages from the catalog records for those that did not name the product, then a fetch service for pages that block scripts. An entry is listed only when a page title, site name or heading carries the product's name. 68 pages whose title is in another script or under a shorter brand were accepted by hand, each with its reason recorded.

**How the text was checked.** Entries were written from the catalog record only, in 73 batches, and each batch was reviewed statement by statement by a different model: 6,014 passed as written, 1,061 had a small fix and 113 a misleading statement corrected. A third, refute-first read of a seeded sample of 146 found no misleading statement and 13 small ones, all fixed.

**Page sizes.** The largest files are `README.md` (443 KB, mostly the Held table), Development Tools (437 KB) and Social Media and Influencer Marketing (432 KB) against the 500 KB limit, so each needs a split before another sweep of this size.

**Checked.** All eight checks in `CLAUDE.md` exit 0. `data/changes.json` records 7,188 added, 7 removed and 7 renamed.

## 2027-01-01 — Design and Creative, Legal and the business entries move to subcategory pages (23,697 listed; held 650, unchanged)

Every Design and Creative entry (867), every Legal entry (861) and every entry under Small Business and Field Operations (864) gets one of the headings added below. Each heading has its own page, so 18 pages replace one page and two single-page categories become indexes. Nothing else about any entry changed, which a field-by-field comparison with the previous data confirmed.

**How they were sorted.** Twelve batches, each read against written definitions and tie-break rules with the entry's description, use case and first tool names. A script checked names, order and headings, and a seeded sample of 36 was read by hand. 174 entries fit no heading well and sit in the nearest one.

**Checked.** All eight checks in `CLAUDE.md` exit 0.

## 2027-01-01 — subcategory headings for Design and Creative and Legal, and four business headings in Productivity (23,697 listed; held 650, unchanged)

Design and Creative and Legal each get seven subcategory headings in `SUBCATEGORIES` (`scripts/generate_readme.py`), and Productivity gets four: Back Office Property and Compliance, Bookings Venues and Point of Sale, Field Service Construction and Maintenance, and Inventory Production and Logistics. CONTRIBUTING and the pull request template now name eight categories with subcategories.

**Why now.** The generator refuses a page over 500,000 bytes. The directory feed grew by about 7,400 unlisted servers in two weeks, and at that mix the Small Business and Field Operations page (406,285 bytes) would pass the limit in the next sweep, with Legal (about 390,000) and Design and Creative (about 371,000) close behind (an estimate from recent additions).

**No entry changes.** No entry uses a new heading yet, so the generated files are byte-identical. The entries move in a separate data pull request, as CONTRIBUTING asks. The four business headings replace Small Business and Field Operations, which stays in the list until its entries have moved.

**Checked.** All eight checks in `CLAUDE.md` exit 0.

## 2027-01-01 — contributor requests and the two-week link triage (23,727 → 23,697 listed; held 607 → 650)

Data-only change (no script, workflow or template changes), applied before the twelfth feed-era sweep. Catalog capture date stays `2026-12-18`.

**Added, 13**, each found in the directory feed on 2027-01-01 (31,702 servers) and written against its catalog record and tool names: `Tenderline.uk UK Public Procurement` (#128), `domains.fun` (#130), `Syro` (#136), `IPtorch Patent Search` (#137), `RA Legal: Turkish Citizenship by Investment` and `RA Legal Intake` (#142), `Blazon Agency` (#143), `Warmr` (#144), `Gradually AI Benchmarks` (#133), `whichprogram` (#132), `Clino: Swiss household employment` (#138), `Onbiom` (#140) and `Altworthy` (#141). Some submitted text was edited to match the record: the Tenderline entry takes its catalog name and `C` marker, IPtorch's has no patent-family lookup because no tool performs one, and Blazon's covers the planning tools added since.

**Updated, 3:** `ChefOS` moves to `usechefos.com`, where `chefos.us` now redirects (#134). `BOIM` drops procurement cards and bid notices, which its catalog record no longer carries (#145). `Skryvo` gains blog articles and pictures, which its connector page lists as tools (#127).

**Link triage (#124 and #139).** All 131 links in the 2026-12-28 check were fetched again directly on 2027-01-01, and each failing entry's documentation, endpoint and policy pages too.

- **Moved to Held, 43:** 41 that failed both weekly checks and the direct fetch with no other page naming the product, plus `AgenticCart` (its site says it is shutting down) and `Handsome Local` (HTTP 410).
- **Re-pointed, 9**, each to a page that answers and names the product: `Data Cleaner`, `Tasawur`, `HealthcareBase`, `Clearparty`, `Billy Bets`, `Aisle Wedding`, `ShinAPI`, `VibeFix` and `PermitOps`.
- **Kept, 8 repeat failures:** 7 answer normally, and `포켓CU (PocketCU)` reads through a fetch service.
- **One strike, 42:** failed for the first time in the 2026-12-28 check and still failing. They wait for the next one.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest` and live, `feed_diff.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` (`78` linted, `0` entry-level errors): all exit 0. `data/changes.json` records 13 added, 43 removed, 0 renamed.

## 2026-12-27 — tenth Splice: the ground beneath us (23,727 listed and 607 held, unchanged)

A new Splice in `docs/stacks/`, the first with more than four connectors. No entry changes: `data/connectors.json` and `data/changes.json` are untouched (`23,727` listed and `607` held). The README tip is also unchanged: it still shows the ninth Splice, because 24 connectors is a long tip and moving it is the maintainer's call.

**The Splice.** [The ground beneath us](stacks/2026-12-27-ground-beneath-us.md): 24 connectors in six phases, running in Claude. Residents of a mobile-home park get a sale notice and try to make an offer for the land before a legal deadline. `FloodSimple Research` and `Publick` are new (both added in the 2026-12-18 sweep), and the other 22 are proven, as the composition rule in CONTRIBUTING asks. Marked composed, not yet field-tested.

**Checked against.** Every connector name and link matches its `data/connectors.json` entry. All 24 were live in the directory feed on 2026-12-27, and each step was compared with the vendor's own pages or source code. The draft used `Atria - Site Intelligence` for the parcel and owner; its site has answered `402` since the 2026-12-21 link check, so on 2027-01-01 that step moved to `Realie`, whose catalog record covers parcel records and owners in all 50 states. The documentation covers the whole job for 20 (for `Realie`, its catalog record). It covers part of it for four: `PermitStack` and `Publick` by place, `Company Registry Lookup` by state, and `CREparser Deal Review` because its maker doesn't mention lot-rent rolls. Only the legal research step was run (Midpage, on Maine's 10 M.R.S. section 9094-A and *Crown Communities v. Austin*, SJC-13841). No other connector was run.

**Files.** `docs/stacks/2026-12-27-ground-beneath-us.md` (new); `site-data/stacks.json` regenerated (from 9 Splices to 10).

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint`, and `bash scripts/lint_category_pages.sh` (`78` linted, `0` entry-level errors) all exit 0.

## 2026-12-22 — Deploy Report leaves Held (23,726 → 23,727 listed; held 608 → 607)

One entry, as its founder asked in [#125](https://github.com/rdmgator12/awesome-claude-connectors/issues/125). Data-only change (no script, workflow or template changes). Catalog capture date stays `2026-12-18`.

- **Deploy Report** (Data and Analytics, Company and Market Intelligence, `C`): held on 2026-12-08 because `deploy.report` answered direct fetches with `429`. It is now listed at `https://registry.deploy.report/docs/mcp`, the documentation page in its catalog record. That page (read live through a fetch service on 2026-12-22, title "MCP tool catalog · DEPLOY") calls the product DEPLOY, as the catalog description does, gives the same endpoint as the record (`https://registry.deploy.report/mcp`) and lists the same 12 tools.
- Every capability in the entry's text is in its catalog record (feed read 2026-12-22, 26,653 servers).

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` (`78` linted, `0` entry-level errors): all exit 0. `data/changes.json` records 1 added, 0 removed, 0 renamed, dated `2026-12-23` (the export uses UTC).

## 2026-12-18 — ninth Splice: triage for an uncharacterized metagenomic protein (23,725 listed and 608 held, unchanged)

A new Splice in the README tip and in `docs/stacks/`. No entry changes: `data/connectors.json` and `data/changes.json` are untouched (`23,725` listed and `608` held).

**The Splice.** [Triage for an uncharacterized metagenomic protein](stacks/2026-12-18-uncharacterized-metagenomic-protein.md): `mgdb: metagenomic database` (added in #118) with `bioRxiv`, `PubMed`, and `ChEMBL`, running in Claude. A computational biology researcher starts with an uncharacterized protein sequence from a sequencing run: match close relatives, inspect Pfam domains, neighboring genes on the contig, source samples, and distant Foldseek structural hits in mgdb; check pre-peer-review preprints and publication status in bioRxiv; pull peer-reviewed citations, abstracts, related articles, and PMC full text in PubMed; and check bioactive compounds, bioactivity data, mechanisms of action, and ADMET properties for matching targets in ChEMBL. One new Anthropic-built connector and three proven ones, as the composition rule in CONTRIBUTING asks. Marked composed, not yet field-tested.

**Checked against.** Every step names only capabilities stated in each connector's `data/connectors.json` entry and live `2026-12-18` feed record (`description` and `tool_names`), including mgdb's read-only beta status and hourly limits.

**Files.** `docs/stacks/2026-12-18-uncharacterized-metagenomic-protein.md` (new) and the tip in `README.template.md`; `README.md` and `site-data/stacks.json` regenerated (`stacks.json` goes from 8 Splices to 9). The page and the tip carry the same paragraph.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest` and live check (`54` verified pairs, `0` unverified, `0` stale), `feed_diff.py --selftest`, `awesome-lint`, and `bash scripts/lint_category_pages.sh` (`78` linted, `0` entry-level errors) all exit 0.

## 2026-12-18 — allowlists for `mgdb: metagenomic database` and 10 near-miss domains (23,714 → 23,725 listed; held 608, unchanged)

Maintainer allowlist follow-up to the eleventh feed-era sweep (#117), kept separate from the data-only sweep per `CLAUDE.md`. Adds `mgdb: metagenomic database` to `ANTHROPIC_BUILT` (`scripts/generate_readme.py`) and 10 directly verified near-miss `(name, host)` pairs to `VERIFIED` (`scripts/name_url_check.py`), together with their 11 listed entries (`generate_readme.py` and `name_url_check.py` both reject allowlist records without a matching listed entry).

- **`ANTHROPIC_BUILT` (`A`, 1 added → `16` total):** **mgdb: metagenomic database** (`conjectures.claude.com/methods/mgdb`, Healthcare and Life Sciences; HTTP 200).
- **`VERIFIED` near-miss domains (`C`, 10 added → `54` total):** **abacusTax** (`abacus-ai.it`, Legal), **Atalı Kuyumculuk** (`atalikuyumculuk.com/claude`, Lifestyle and Local / Shopping Deals and Price Comparison), **Casa × Truth** (`casaxtruth.eu/en/mcp`, Lifestyle and Local / Real Estate and Housing), **CPZAI** (`ai.cpz-lab.com`, Finance and Trading / Trading Brokerage and Wealth Management), **Kıbrısyolcu** (`www.kibrisyolcu.com`, Travel / Trip Planning and Destination Guides), **Screen Recorder for AI** (`screenrecordforai.com`, Development Tools), **Sentinel Risk Group** (`sentinelriskgrp.com`, Healthcare and Life Sciences), **Tezgah** (`tzgah.com`, Productivity / Small Business and Field Operations), **violetCRM** (`www.violetxxm.com`, Marketing and Sales / CRM and Pipeline Management), and **Widełki Płacowe** (`widelkiplacowe.pl`, Finance and Trading / Accounting Payroll and Financial Planning).

**Checked against.** Every one of the 11 pages was fetched directly and returned HTTP 200 confirming the product (`violetCRM` verified via `og:site_name='violetCRM'` and `og:title='violetCRM — practical CRM for growing SMB teams'`). All 11 entries were independently reviewed against their catalog records and tool names (two minor grounding fixes on `CPZAI` and `Atalı Kuyumculuk`). Overall markers: `16 A`, `22,444 C`, `1,265` partner/unmarked. Largest category page is `categories/productivity.small-business-and-field-operations.md` at `406,287` bytes (`81.3%` of the 500,000-byte render ceiling); `site-data/search.json` is `2,242,281` bytes.

**Checked.** `generate_readme.py --selftest` and `--check` (`23,725 listed + 608 held | 33 categories | 79 files`), `export_site_data.py --check` (`39 files`) and `--selftest`, `name_url_check.py --selftest` and live check (`54` verified pairs, `0` unverified, `0` stale), `feed_diff.py --selftest`, `awesome-lint`, and `bash scripts/lint_category_pages.sh` (`78` linted, `0` entry-level errors) all exit 0. `data/changes.json` records `11 added, 0 removed, 0 renamed`, dated `2026-12-18`. Offline post-change `feed_diff.py` drops section 1 from `47` to `36` (`29` unmatched known non-adds + `3` tobacco + `3` pre-commit hook deferrals + `1` URL-as-name deferral).

## 2026-12-18 — eleventh feed-era sweep (20,863 → 23,714 listed; held 411 → 608)

Built against the live directory feed captured at sweep time, **24,338 servers** (`anthropic` 11, `community` 23,030, `partner` 1,297; `total=24338`, `next_cursor=None`), and a **2,147-slug** `/marketplace/plugins/` web sitemap (`1,993` unique after stripping `-connector`). Data-only update (no script, workflow, template, or documentation policy changes). Catalog capture date moves to `2026-12-18`; `last_updated` moves to `December 18, 2026`.

Count derivation:

- 20,863 listed + 411 held at sweep open (post-#116)
- − 59 two-surface removals (all absent from both live feed and live sitemap; 0 saved on web; bogus `github` slug hits fixed and confirmed HTTP 404 on both surfaces; 3 same-vendor checks confirmed true removals: `Reva`, `QR Code Generator`, `Replies for Reddit`) = 20,804
- 15 renames in place (same vendor URL/endpoint/docs, recorded in `data/changes.json` as renames): `Able SEO by VibeSEO` → `SEO by VibeSEO`, `mcp.nerve.mattemena.com` → `Matte Nerve`, `europe-west1-heatpump-ai.cloudfunctions.net` → `HeatPump AI`, `NEAR Registry` → `The National Emergency AED + Resource (NEAR) Registry`, `Chime Scheduler` → `Chime Scheduler: LinkedIn Post & Social Media Scheduler`, `Adzviser Amazon Seller Central` → `Adzviser Amazon Seller`, `CrakSEO Search Console` → `Free Google Search Console (GSC) & Bing Webmaster Tools by CrakSEO`, `CrakSEO SEO Site Audit` → `SEO Site Audit: Technical SEO Checker & Page Speed by CrakSEO`, `Overpass.ch` → `Query world map data`, `AI Search Checker` → `Get My Site Found by AI`, `README Checker` → `Improve My README`, `Kottos AI` → `Kottos AI Observatory`, `Risale MCP Klasik Eserler` → `Classical Islamic Library`, `Risale MCP Tefsir` → `Tafsir Library`, `Workopia Hiring Inteliigence` → `Workopia Hiring Intelligence`
- + 97 held graduations (of 118 candidates; 21 rejected and left in `held`: 1 product mismatch `GetYaData`, 16 generic vendor/docs/help-center or unchanged holds, 4 shared multi-product landing pages without dedicated anchor; `My Notes` upgraded to `my-notes.app/ai-assistants` and `Cash For My Note Calculators` upgraded to `cashformynote.com/developers`; `8` of `9` held rows absent from the feed are also absent from the sitemap and stay held) = 20,901 listed, 314 held
- + 2,813 new verified adds (from 3,170 unmatched non-held candidates: 2,832 probed & drafted across 9 shards → 2,815 authored + 17 demoted to `held`; 2 deferred on commit-hook name match below; plus 277 of 279 `new_held` added, 1 deferred on commit-hook name match and 1 deferred for URL-as-name; 30 known non-adds/folded variants, 15 renames, 11 PR #3 entries, 3 tobacco exclusions) = **23,714 listed + 608 held** (`314 + 277 + 17`)

**Deferred / excluded outside PR #2 (18 entries):**

- **PR #3 maintainer allowlists (11):** `mgdb: metagenomic database` (`conjectures.claude.com/methods/mgdb`, `ANTHROPIC_BUILT` candidate) and 10 verified near-miss domains (`name_url_check.py` `VERIFIED` candidates).
- **Tobacco / nicotine exclusions (3):** `mcp.neptunecigar.com`, `VapeShop`, and borderline `Vape Laws & Tax Tools` (`vapesocietysupplies.com/vape-laws-tax-tools/`, held out pending maintainer ruling on PR #108). `Susman Insurance Agency` was confirmed a false positive and listed.
- **Global pre-commit hook deferrals (3):** two listed candidates (a US remote-nursing job board on `rnjobsremote.com` and a Brazilian condominium-management app on `doctorcondo.com.br`) and one held candidate (a German physician job board on `klaro.tools`) — each catalog name matches a clinical-title/credential shape tripped by the local pre-commit hook; kept out of both `connectors` and `held` pending maintainer hook decision (same pattern as the 2026-10-30, 2026-11-22, 2026-12-08, and 2026-12-14 deferrals).
- **URL-as-name deferral (1):** `https://seencio.com/api/mcp` (held candidate; `generate_readme.py` rejects `://` in `name`, same naming pattern as `Fleetwire` and `Katalis` on 2026-12-14).

**New held (`294` = `277` probe-held + `17` reviewer-demoted):** `212` where no fetched page title or heading names the product, `31` HTTP 4xx/5xx errors, `16` connection refused, `8` sharing a vendor URL with a listed or sibling entry, `2` timeouts, `2` explicit port in URL, `2` no distinctive tokens to verify automatically, `1` redirect without readable page, `1` empty page, `1` remote disconnect, `1` punycode host (`Falım`), and `17` demoted during independent review (bare SPA shells, staging placeholder, product-page mismatch, bio card, pre-launch waitlist, maintenance page). Raw probe strings were rewritten into concise prose so every held row passes `generate_readme.py` text/markup checks.

**Entry text, review, and markers.** All `2,815` new authored drafts and `97` graduated drafts were independently reviewed against their raw catalog records and tool names: across the 3 new-entry review shards (`2,832` total in), `2,612` unchanged, `150` minor fixes, `25` misleading fixes (read-vs-write / unsupported-claim corrections), `40` category moves, and `8` newly demoted to `held` (on top of `9` carried demotions = `17`); across the `97` graduations, `2` misleading fixes and `8` minor fixes. Validator catch fixed during review: `Auto[SQD]` → `Auto SQD` (square brackets rejected by `generate_readme.py`). `9` listed entries synced from `C` to partner tier (`marker: null`): 4 exact agreed (`Consensus`, `Paddle`, `Trellis`, `Modal`) and 5 verified partner matches (`Bubble MCP`, `Abacum.ai`, `Margins`, `Subtotal`, `Clarity AI`); 4 split-tier entries (`Qase Test Management`, `Noteplan`, `Finance Toolkit`, `Lindo AI`) stayed unmarked (`null`). Overall markers: **`15` `A`, `22,434` `C`, `1,265` partner/unmarked** (new partner-tier entries include `Bitdefender`, `Justworks Official MCP Server`, `Revyl`, `Runway Dev`, and graduated `TopCounsel by The L Suite`). `trexCloud` is now listed under its corrected catalog spelling, clearing its previous drift.

**Security screen (5 checks):** `48` `prompt_injection` hits adjudicated benign (46 ChatGPT `"Developer Mode"` setup docs, 2 `"system prompt"` tool copy; 0 true injections), `26` `brand_in_name` hits cleared (honest third-party integrations / generic terms), `1` `near_brand_domain` cleared (`Eigma Note` on `eigma.app`), `4` `http://`-only URLs upgraded to verified `https://` (`Animate4Me`, `Brainstorm Map`, `NoteSupreme`, `Margyn`), `0` `gov_styled` hits, `1` punycode host held (`Falım`).

**Page sizes & post-sweep diff.** Largest category/subcategory pages (500,000-byte render ceiling): `categories/productivity.small-business-and-field-operations.md` `405,838` bytes (81.2% — crossed the 80% warning threshold), `categories/legal.md` `389,310` bytes (77.9%), `categories/design-and-creative.md` `371,250` bytes (74.2%), `categories/development-tools.md` `351,124` bytes (70.2%), `categories/social-media-and-influencer-marketing.md` `325,053` bytes (65.0%). `site-data/search.json` is `2,241,199` bytes. Post-sweep offline `feed_diff.py` reports `47` candidate adds (`29` unmatched known non-adds + `11` PR #3 + `3` tobacco + `3` pre-commit hook deferrals + `1` URL-as-name deferral; `PDF Tools` is the 30th known non-add and matches listed `PDF Tools`), `0` in section 1a, `3` removal candidates (`Bansaj`, `PageHub`, `POMA Grill`, as before), and `11` marker diffs (the `4` split-tier entries, `Clarity AI`, `PDF Tools`, and `5` Anthropic-built `A` entries). The Splice stays unchanged (PR #4).

**Checked.** `generate_readme.py --selftest` and `--check` (79 files, 0 errors), `export_site_data.py --check` (39 files) and `--selftest`, `name_url_check.py --selftest` and live check (`23,714` listings, `44` typo-shaped pairs, `0` unverified, `0` stale), `feed_diff.py --selftest`, `awesome-lint`, and `bash scripts/lint_category_pages.sh` all exit 0. `data/changes.json` records `2,910 added, 59 removed, 15 renamed`, dated `2026-12-18`.

## 2026-12-18 — `feed_diff.py` accepts `/marketplace/plugins/` and splits section 8 (20,863 listed and 411 held, unchanged)

Tooling and docs change only (no `data/`, `README.md`, `categories/`, or `site-data/` changes).

Friday's scheduled `feed-diff` run (`50340158955`) failed with `sitemap yielded 0 connector slugs` after Anthropic redirected `claude.com/marketplace/connectors` to `/marketplace/plugins` (serving MCP connectors alongside non-connector Claude Code plugins, LSPs, skills, and agent packs; `claude.com/sitemap.xml` now lists 2,147 non-localized `/marketplace/plugins/<slug>` URLs and 0 `/connectors/` or `/marketplace/connectors/` URLs, with 159 ending in `-connector` and 154 paired with a bare stem twin).

- **`scripts/feed_diff.py`:**
  - `LOCALE_PREFIX` and `SITEMAP_LOC` now accept `/connectors/`, `/marketplace/connectors/`, and `/marketplace/plugins/`, still excluding locale-prefixed duplicates and bare index URLs. Added `parse_sitemap_slugs()` (skipping empty slugs after `strip("/")`) and `normalize_slug()` (stripping a trailing `-connector` suffix without collapsing the bare suffix itself).
  - `build_report()` keeps raw sitemap slugs for display and suffix classification while matching against both raw and `-connector`-normalized forms, updates the summary and `write_snapshot()` note, and notes in section 3 that `/marketplace/plugins/` mixes connectors with non-connector plugins (so verify section 4 matches before assuming retention).
  - Section 8 is split into **8a** (unmatched slugs ending in `-connector` or matching a feed record by name or slug — high-signal connector adds or naming drift) and **8b** (other unmatched `/marketplace/plugins/` slugs not in the feed — mostly non-connector plugins, kept in full in `--full-out` and capped in the issue).
  - `--selftest` adds coverage for `parse_sitemap_slugs()`, `normalize_slug()`, `-connector` `on_web()` matching, and the section 8a/8b split and cap line.
- **`CONTRIBUTING.md`:** updated "The two surfaces" to note `claude.com/marketplace/plugins` serves connectors alongside non-connector plugins (scope stays MCP connectors) and to describe the three accepted paths, `-connector` normalization, and section 8a/8b split.

**Checked.** All eight `CLAUDE.md` checks passed (`generate_readme.py --selftest` and `--check`: 20,863 listed + 411 held, 79 files; `export_site_data.py --check`: 39 files, and `--selftest`; `name_url_check.py --selftest`; `feed_diff.py --selftest`; `awesome-lint`; `bash scripts/lint_category_pages.sh`: 78 linted, 0 entry-level errors). Live `python3 scripts/feed_diff.py --out /tmp/acc-sweep-2026-12-18/feed-diff-capped.md --full-out /tmp/acc-sweep-2026-12-18/feed-diff-full.md` exited 0 (40,486 bytes capped, 836,286 bytes full): 24,338 feed servers, 2,147 sitemap slugs (1,993 unique after stripping `-connector`), 20,766 matched (exact 20,562, loose 46, domain 158), 3,170 candidate adds, 0 namesakes, 402 held graduation candidates, 77 removal candidates, 37 web-only entries, 1,625 URL diffs, 18 marker diffs, 204 non-exact matches, 103 in section 8a, 534 in section 8b.

## 2026-12-17 — link check #110 triage: 16 moved to Held, 1 re-pointed (20,878 → 20,862 listed; held 395 → 411)

Data-only update (no script, workflow or template changes). Catalog capture date stays `2026-12-14`; `last_updated` moves to `December 17, 2026`.

Link check [#110](https://github.com/rdmgator12/awesome-claude-connectors/issues/110) flagged 76 URLs (64 errors, 12 timeouts). 19 of them were also in [#88](https://github.com/rdmgator12/awesome-claude-connectors/issues/88), which makes this their second weekly strike. All 76 were fetched directly on 2026-12-17.

- **16 moved to Held** (second strike, and no page from the catalog record could be read on 2026-12-17):
  - **6 answered with an error again:** **Call Me** (`503`, "Service Suspended"), **AsOf** (`402`, deployment disabled), **QuasarUI MCP** (`451`, "blocked for legal reasons"), **NestCash Intel** (`404`, "Application not found"), **ArcherAI** (`404`; the vendor's home page names a different product) and **FlitIQ — FMCSA Carrier Intelligence** (GitHub repository `404`).
  - **10 could not be reached:** the six `*.rowhousesoftware.com` entries (**Cutline**, **Storyledger**, **Puzzle Column**, **Penny Packet**, **Log Mender**, **Kind Reply**; the vendor's home page loads and names none of them), **mildboard**, **Answa**, **Apricot** and **Tangerine Index**.
- **1 re-pointed:** **Image Annotate**, from `image-annotate-mcp.vercel.app` (`402` in #88, `404` "deployment could not be found" in #110 and on 2026-12-17) to the documentation page in its catalog record, `https://hughqlee.com/mcp/annotate/` (`200`, title "Image Annotate · 이미지 주석").
- **2 second-strike URLs kept listed:** `tomescout.com` and `era.app/context` returned `200` on 2026-12-17.
- **57 first-week errors** wait for the next weekly check (2026-12-21). 25 of them returned `200` on 2026-12-17 (status only; the pages were not read) and 32 still failed. Of the 12 timeouts, 8 returned `200`.

**Limits of the 2026-12-17 fetch.** It ran from a network whose resolver does not answer for some domains, so for the ten "could not be reached" entries it adds little on its own: they rest on the two runner results and the 2026-12-08 direct fetch (which found the six Rowhouse subdomains `NXDOMAIN`). A fetch service was tried as a second read and set aside, because it returned stored copies of five sites that answered with errors directly the same day; its two outright failures (Apricot, Tangerine Index) are noted in those entries. All 16 are still in the directory feed (read 2026-12-17, 23,592 servers), so they are held, not removed.

**Checked.** `generate_readme --selftest` and `--check`, `export_site_data --check` and `--selftest`, `name_url_check --selftest`, `feed_diff --selftest`, `awesome-lint` and `lint_category_pages.sh`: all exit 0. `data/changes.json` records 0 added, 16 removed, 0 renamed, dated `2026-12-17`.

## 2026-12-14 — CONTRIBUTING: one kind of connector stays off the list on purpose (20,878 listed; held 395, unchanged)

CONTRIBUTING's Guidelines now say that a directory connector whose main job is selling tobacco or nicotine products stays off the list, and that the maintainer reviews each case. The list calls itself a directory of every connector in the catalog, so the exclusion is stated rather than silent. Two catalog connectors are left out under it so far: a Swiss vape shop's catalogue (since 2026-11-25) and a US premium cigar retailer (2026-12-14). Connectors about alcohol, betting odds or cannabis licensing are listed as before. No entry changes.

## 2026-12-14 — three maintainer adds: Dr Dynamics F&O Data Reference, Fleetwire and Katalis (20,875 → 20,878 listed; held 395, unchanged)

Three connectors the tenth sweep left out on a naming question, listed on the maintainer's decision of 2026-12-14.

- **Dr Dynamics F&O Data Reference** (Development Tools): left out because a commit hook read the name as a person's title and surname; the hook now clears the exact string. Listed at the reference's own page, `drdynamics.co.uk/reference`.
- **Fleetwire** (Productivity, Small Business and Field Operations) and **Katalis** (Data and Analytics, Company and Market Intelligence): the catalog names each by a web address (`https://api.fleetwire.io/mcp`, `www.meetkatalis.com`), so each is listed under the catalog's author name, as PageHub and Bansaj already are. Katalis is listed at `meetkatalis.com/apis`, the page that names its company-check API; the vendor's home page describes a different product.

**Checked.** Each page was fetched on 2026-12-14: HTTP 200, and its title names the product ("D365 F&O Data Reference: entities, tables and fields", "Rental Booking Software for Independent Operators - Fleetwire", "The APIs — Katalis Developer Platform"). Entry text was drafted from each catalog record by `claude-opus-5-5` and read against the record by `claude-sonnet-5-5`: one passed, two took a minor correction (Fleetwire keeps the record's "and more" and states its one write, Katalis names the CQC rating its use case relies on). `name_url_check.py` needs no record for any of the three. `generate_readme --selftest` and `--check`, `export_site_data --check` and `--selftest`, `name_url_check --selftest`, `feed_diff --selftest`, `awesome-lint`, `lint_category_pages.sh`.

## 2026-12-14 — Travel split into seven subcategory pages (20,875 listed; held 395, unchanged)

Every Travel entry now carries one of the seven headings added in the change below, so Travel is written as an index page plus one page per subcategory, like the five categories split before it. No entry text changed and no entry moved category. The site feed carries the subcategories in `site-data/index.json` and on each row of `site-data/categories/travel.json`.

**Travel** (856): Trip Planning and Destination Guides 253, Hotels and Stays 147, Ground and Water Transport 142, Tours Activities and Attractions 97, Flights and Airports 81, Visas eSIMs and Travel Essentials 70, Hosts and Hospitality Operations 66.

**Method.** As on 2026-11-22: every entry was sorted from its description, use case and tool names (from the 2026-12-14 directory feed capture) against a written rubric, in 7 interleaved batches of 122 or 123, by `claude-opus-5-5`. The sorter marked 54 entries (6.3%) as a poor fit for the nearest heading; they are scattered (pilot and preflight tools, parking and EV charging, marine weather and sailing, maps and geocoding), with no cluster large enough for an eighth heading. The assignments were cross-checked against keywords: 596 entries hit a keyword of their own heading, and the 92 that hit exactly one other heading's keywords and none of their own were each read, with no change (car hire at airports is transport, a hotel's property system is hospitality operations, a hotel pool day pass is an activity). A seeded sample of 40 more was read, also with no change. They were not checked by a person one by one.

**Listed for review, not moved.** Six entries read as belonging to Lifestyle and Local: millio, Boating.Systems, Way, Holla, Easy Meets App and HalalTrip.

Page sizes after the change: the Travel index 1,584 bytes and its largest subcategory page, Trip Planning and Destination Guides, 114,295 bytes, down from 384,394 bytes for the whole category. The largest page on the list is now Legal at 347,277 bytes.

## 2026-12-14 — Travel subcategory headings (20,875 listed; held 395, unchanged)

Travel gets seven subcategory headings in `SUBCATEGORIES` (`scripts/generate_readme.py`): Flights and Airports, Ground and Water Transport, Hosts and Hospitality Operations, Hotels and Stays, Tours Activities and Attractions, Trip Planning and Destination Guides, and Visas eSIMs and Travel Essentials. CONTRIBUTING and the pull request template now name Travel among the six categories with subcategories.

**Why now.** `categories/travel.md` is 384,394 bytes against the generator's 500,000-byte page limit, up from 304,203 bytes on 2026-12-08. At that rate it reaches the limit within about two weekly sweeps (an estimate). A category without subheadings cannot be split, so the headings come first.

**No entry changes.** No Travel entry has a subcategory yet, so the generated files are byte-identical and Travel is still written as one page. The 856 Travel entries get their subcategories in a separate data pull request, as CONTRIBUTING asks for a new heading.

**Checked.** `generate_readme --selftest` and `--check`, `export_site_data --check` and `--selftest`, `name_url_check --selftest`, `feed_diff --selftest`, `awesome-lint`, `lint_category_pages.sh`.

## 2026-12-14 — verify 11 near-miss domains in `name_url_check.py`, list their entries, and a naming line (20,864 → 20,875 listed; held 395, unchanged)

Maintainer follow-up to the tenth sweep below, which left these 11 out. `name_url_check.py` fails on a listed name and domain that sit one or two characters apart until a `VERIFIED` record exists, and it also fails on a record with no listed entry, so the records and the entries land together, as the eight did on 2026-12-08.

**Listed (11), each with its record.** **FRCEM Mentor** (`frcementor.com`, the domain shares one `m`), **Grünerator** (`gruenerator.eu`, `ü` as `ue`), **Gülenler Altın** (`gulenleraltin.com`, Turkish `ü` and `ı`), **Meeting Notes AI** (`meetingnoteai.com`, drops an `s`), **ParcelHeaven** (`parcelsheaven.com`, adds an `s`), **Statsprøven** (`statsproven.no`, `ø` as `o`), **Swiss Kosher** (`swiss-koscher.ch`, the site and domain use the German spelling), **CreonOS** (`creonai.io/connect`, CreonAI is the vendor), **TipTalk** (`tipstalks.com`, adds an `s` to each word), **WeValue AI** (`wevalueuae.ae`, adds `uae`) and **Yapı Arenası** (`yapiarenasi.com`, Turkish `ı`). All 11 carry `C`. Categories: Education 2, Lifestyle and Local 4, Productivity 2, and one each in CMS and Web Building, Design and Creative, and Government and Nonprofit.

**Checked against.** Every one of the 11 pages was fetched again on 2026-12-14: each returned HTTP 200 on the listed host, and its `<title>` or `og:site_name` names the product (the title is quoted in each record). Entry text is the sweep's, drafted from the catalog record (`claude-sonnet-5-5`) and reviewed by a second model (`claude-opus-5-5`: 9 passed, 2 took a minor correction). The sweep's third-model second read had not covered these 11, because they were set aside before it ran, so its two checks (each action has a tool, the catalog's country is kept) were applied here by a third model (`claude-mythos-5-2`) against each record's tool names and description: 0 corrections.

**Naming.** CONTRIBUTING's Naming section now states the `Name (domain)` form the tenth sweep used for four entries whose catalog author field only repeats the product's name. No script change: `feed_diff.py` has matched that form since the matcher change below.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest` (`44` verified pairs, `0` unverified, `0` stale), `feed_diff.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` (`71` pages, `0` errors) all pass. `data/changes.json` records `11 added, 0 removed, 0 renamed`, dated `2026-12-14`.
## 2026-12-14 — eighth Splice: the freelancer's December close (20,864 listed and 395 held, unchanged)

A new Splice in the README tip and in `docs/stacks/`. The tip had shown the 2026-11-22 Splice since that sweep, because a new one changes `README.template.md`, which a data change does not touch. No entry changes: `data/connectors.json` and `data/changes.json` are as the sweep below left them.

**The Splice.** [The freelancer's December close](stacks/2026-12-14-freelancer-december-close.md): `TaxComposer` and `Ted the Tax Guy`, both added in the sweep below, with `Intuit QuickBooks` and `Google Calendar`, running in Claude. A US freelancer who paid two subcontractors closes the year in one conversation: the year's profit and loss and the A/R aging report from QuickBooks, a self-employment tax and per-quarter estimate and the next deadlines from Ted the Tax Guy, W-9 requests and 1099-NEC drafts in TaxComposer, the dates on Google Calendar. Two new connectors and two proven ones, as the composition rule in CONTRIBUTING asks. Marked composed, not field-tested.

**Checked against.** Each step names only what the connector's own catalog record states in the 2026-12-14 feed capture (description and tool names): for `Ted the Tax Guy`, the self-employment tax estimate with a per-quarter amount, the prior-year safe harbor, federal deadlines for the self-employed and answers cited to IRS pages, described there as general information and not tax advice; for `TaxComposer`, W-9 requests with explicit contact permission, invitation status, 1099-NEC drafts from confirmed saved records and reviewed annual totals, draft validation and a private review page, with a statement that the connector cannot sign, approve, pay for or submit a return. Both vendors' home pages were read the same day through a fetch service and name the product and the same job. The write-up states no deadline, threshold or tax figure of its own, and says the filing and the payments stay with the person.

**Files.** `docs/stacks/2026-12-14-freelancer-december-close.md` (new) and the tip in `README.template.md`; `README.md` and `site-data/stacks.json` regenerated (`stacks.json` goes from 7 Splices to 8). The page and the tip carry the same paragraph.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` (`71` pages, `0` errors) all pass. The export resolves all four connectors to listed entries whose URLs agree with `data/connectors.json`.

## 2026-12-14 — tenth feed-era sweep (16,253 → 20,864 listed; held 293 → 395)

Built against the live directory feed captured at sweep time, **21,292 servers** (`anthropic` 10, `community` 19,992, `partner` 1,290), and a **1,303-slug** web sitemap (superseding feed-diff issue [#95](https://github.com/rdmgator12/awesome-claude-connectors/issues/95)). Data-only update (no script, workflow or template changes); it uses the matcher from the entry below. Catalog capture date moves to `2026-12-14`; `last_updated` moves to `December 14, 2026`. The feed grew by 4,722 servers in six days, and 929 of the candidates carry catalog dates before 2026-10-30 although they were not in the 2026-11-25 capture.

Count derivation:

- 16,253 listed + 293 held at sweep open
- − 1 two-surface removal: `Gravity` is absent from all 21,292 feed servers (by name and by vendor domain) and from the 1,303-slug sitemap, and its `/marketplace/connectors/gravity` page returns 404 = 16,252
- 1 rename in place: the catalog now calls `Finology Software: Federal Student Loan Engine` `Finology Student Loan Engine` (same vendor URL and endpoint)
- + 4,612 adds from 4,772 candidates: 4,772 unmatched feed entries − 40 known non-adds and folded variants (the 38 the 2026-11-25 capture already held, a second `PDF Tools` record, `Enigma Vault - EU`) = 4,732 worked; 102 of those → Held; 18 left out (below)
- = **20,864 listed + 395 held** (`293 + 102`)

**Left out (18).** `11` verified, written entries whose name and domain differ by one or two characters wait for a `name_url_check.py` `VERIFIED` maintainer PR, as eight did on 2026-12-08: `FRCEM Mentor`, `Grünerator`, `Gülenler Altın`, `Meeting Notes AI`, `ParcelHeaven`, `Statsprøven`, `Swiss Kosher`, `CreonOS`, `TipTalk`, `WeValue AI`, `Yapı Arenası`. `3` are second catalog records of a connector listed in this sweep and are folded into it: a second `CerebrixOS` record (identical 192 tools, same author and one-liner, a second endpoint), `The NLS — el MLS de España` (the Spanish-language edition of `The NLS — the MLS for Spain`, identical 23 tools) and `UseBeads (no account)` (14 of its 15 tools are `UseBeads`'s own). `2` have a catalog name that is itself a web address, which the list cannot print as a name. `1` is an age-restricted tobacco retailer, left out under the maintainer's 2026-11-25 ruling on a vaping retailer, as the sweep session reads that ruling. `1` verified, written entry is deferred because its catalog name pairs a title with a proper noun, a shape the repository's commit hook refuses as a possible personal name; it waits for a hook exception that is the maintainer's to add, as two job-board names did on 2026-12-08.

**Same-name products.** This is the first sweep after the matcher change below, which surfaced 10 records that share a listed entry's name. `Attesté` and `士業AI` have names of their own and are listed as they are. Eight take a distinguishing name: `Affinity by Canva`, `Aurora by Aurora Labs`, `AURA by CrossnoKaye` and `ClickUp by Marco Pfeiffer` follow the `Name by Vendor` rule; `Dash (dash.app)`, `Consensus (goconsensus.com)`, `Trellis (trellisapp.co.uk)` and `Website Auditor (website-auditor.io)` take the vendor's domain because the catalog's author field repeats the product's name. Maintainer ruling, 2026-12-14, on both points: the domain form for those four, and the author's name for the second `ClickUp`.

**Vendor URLs.** Every candidate's declared URL was fetched directly once, then `71` unreached pages again over public DNS from the sweep machine's own network, `1,436` alternates the catalog record links (documentation root, documentation page, endpoint host), `160` documentation pages for candidates sharing a URL, and `67` pages through a fetch service where the site refused or dropped the direct read. One rule scored all of them: the page's `<title>`, `og:site_name`, `og:title`, `application-name` or `<h1>` names a distinctive part of the product itself. Of the 4,612 listed, `3,930` rest on the declared URL (`13` after a cross-domain redirect that still names the product), `502` on the documentation or endpoint host, `103` on a page of their own where siblings share the vendor's root, `55` on the fetch-service read, and `22` on the sweep session's own reading of a page fetched directly whose title names the product in its own script (Arabic, Hebrew, Cyrillic, Korean, Thai) or under the brand the site uses. Held this sweep (`102`): `45` where no fetched page title or heading names the product, `42` sharing a vendor URL with a sibling or a listed entry with no page of their own, `7` unreadable directly whose second read did not confirm the name, `6` dead or without DNS, and `2` unreachable both ways.

**Entry text and review.** All 4,612 listed entries were drafted in 59 batches from each connector's raw `one_liner`, `description` and `tool_names` only (`claude-sonnet-5-5`, with mechanical validation against `generate_readme.py`), then **every one was reviewed by a second model** (`claude-opus-5-5`) beside its record: `3,862` passed, `637` got a minor correction and `113` were corrected as misleading. A third model (`claude-fable-5-2`) then tried to refute a seeded sample of 118, two per batch: `106` clean, `9` minor, `3` misleading (two named an action no tool performs, one dropped the country the catalog limits the connector to). Because of those three, the third model re-read **every entry then due to be listed (4,613)** on those two checks only and corrected `117` (`28` actions without a tool, `89` dropped places); it found the three sampled cases again unprompted. The nine minor sample slips were corrected by hand from their records, and two use cases were reworded after the commit hook read an age beside a proper noun as a possible personal name. Not re-measured: the sample's minor-slip rate outside those two checks (9 of 118) describes the text before the nine fixes and has not been sampled again.

**Security screen** (five checks across every candidate): `33` names carrying a brand token on another vendor's domain (third-party integrations for Google, Meta, Shopify, LinkedIn, TikTok, QuickBooks, ClickUp and the like), `12` `http://`-only declared URLs (`11` listed on a verified `https://` address, `1` held), `8` domains near a big brand's name (none an impersonation), `2` endpoints on a brand's domain (an Atlassian Forge app and Zoom's own), `1` government-styled title (a commercial API over SAM.gov data on its own domain), `1` punycode host (listed on the vendor's documentation domain instead) and `92` catalog texts that address an assistant or describe what it must do, all read: consent, confirmation and routing language; none acted on. The writers separately flagged `22` records as sensitive (connectors that handle personal data, or are named for the individual who published them); all are listed except the tobacco retailer.

**Markers and post-sweep diff.** `5` exact-match listed entries moved from `C` to partner tier (`lemlist`, `Titan Email`, `KoalaFix`, `Fingerprint`, `DeepIP`), where every matched feed record is the listed vendor's and agrees; `4,603` of the new entries carry `C` and `9` are partner tier (`15` `A`, `19,597` `C`, `1,252` partner/unmarked overall). Post-sweep offline `feed_diff.py` reports `58` candidate adds (the `40` known non-adds and the `18` left out), `0` in section 1a, and `3` removal candidates (`PageHub`, `Bansaj`, `Streamline`, as before). Largest category page is `categories/travel.md` at `384,394` bytes (against the 500,000-byte render ceiling); `site-data/search.json` is `1.97 MB`. The Splice stays unchanged.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` (`71` pages, `0` errors) all pass. `data/changes.json` records `4,612 added, 1 removed, 1 renamed` (`finology-software-federal-student-loan-engine` → `finology-student-loan-engine`), dated `2026-12-14`.

## 2026-12-14 — `feed_diff.py` tells same-name products apart by vendor

Tooling change, kept apart from data per `CLAUDE.md`: `scripts/feed_diff.py`, `CONTRIBUTING.md` and this file. `data/`, `README.md`, `categories/` and `site-data/` are untouched.

**What was wrong.** The matcher took every feed record whose name equals a listed entry's name as that entry. A second product with the same name, from another vendor, was matched `exact` and never reached the candidate adds. On the 2026-12-14 feed (21,292 servers) that hid 10 records: a second `Aura`, `Dash`, `Trellis`, `Consensus`, `Aurora`, `Affinity`, `ClickUp` and `Website Auditor`, `Attesté` beside `Attest`, and `士業AI`. It also matched Elucidata's `Polly` record to the other vendor's `Polly`, although the list already carries `Polly by Elucidata`.

**What changed.** When several feed records carry one listed name, only those that link the listed URL's vendor are the listed entry: the same host or a subdomain of it in the record's author URL, documentation or endpoint, the owner on a shared code host, and Anthropic's own hosts counted as one vendor. When none links it, one record stands in for the entry: the one whose tier fits the listed marker, then the oldest. A record that links nothing stays with the entry. The others come back unmatched, and the report lists them in a new section 1a beside the listed entry whose name they share (`namesakes()` returns them to sweep scripts). A namesake already listed as `Name by Vendor` or `Name (Vendor)` on its vendor's URL matches that entry. A lone record with the listed name is matched as before: a different URL alone is not a different product, and section 5 reports those. `CONTRIBUTING.md` (Naming) now states the `Name by Vendor` rule the list already followed for `Polly by Elucidata`.

**Not changed.** Names that differ only in their non-ASCII part still share one key (`士業AI` and `AI事業変革シミュレーター` both reduce to `ai`). The vendor rule separates such a pair when both records are in the feed; the key itself is as before.

**Effect on the 2026-12-14 capture**, old and new matcher run on the same pinned feed and data: matched records 16,241 → 16,231; candidate adds 4,762 → 4,772, 10 of them in section 1a; one match moved (`Polly` to `Polly by Elucidata`), so web-only entries go 35 → 34; URL differences 1,330 → 1,319; marker mismatches 25 → 20. No record became matched that was unmatched, and no other match changed.

**Checked.** `feed_diff.py --selftest` passes with nine new planted cases. The five that state the new behaviour were also run against the `main` copy of the script and fail there, as they must. The hostile-text report case now covers nine tables, with a same-name pair planted so section 1a prints. `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `awesome-lint` and `bash scripts/lint_category_pages.sh` pass.

## 2026-12-08 — verify 8 near-miss domains in `name_url_check.py` and add entries (16,243 → 16,251 listed; held 294, unchanged)

Maintainer `name_url_check.py` `VERIFIED` update (kept separate from the data-only ninth sweep PR #92 per `CLAUDE.md`): added eight directly read, independently reviewed connectors from the 2026-12-08 capture whose legitimate vendor domains differ from their display names by 1–2 characters (transliterations, dropped vowels, `&` → `n`, or `-app`): **Legal LexFlow** (`legalexflow.com`), **NXTL eSIM** (`nxtlsim.com`), **Podatek Giełdy** (`podatekgieldy.pl`), **Rapid Reports** (`rpdreports.com`), **Relic AI** (`relic-app.com`), **Schedule & Chill** (`schedulenchill.com`), **UstaYakın** (`ustayakin.com`), and **Wärmepumpen-Vorcheck** (`waermepumpen-vorcheck.de`).

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest` (`33` verified pairs, `0` unverified, `0` stale), `feed_diff.py --selftest`, `.github/lint/node_modules/.bin/awesome-lint`, and `bash scripts/lint_category_pages.sh` (`71` pages, `0` errors) all pass. `data/changes.json` records `8 added, 0 removed, 0 renamed`, dated `2026-12-08`.

## 2026-12-08 — ninth feed-era sweep (13,119 → 16,243 listed; held 161 → 294)

Built against the live directory feed captured at sweep time, **16,570 servers** (`anthropic` 10, `community` 15,282, `partner` 1,278), and a **1,290-slug** web sitemap (superseding feed-diff issues [#74](https://github.com/rdmgator12/awesome-claude-connectors/issues/74) and [#85](https://github.com/rdmgator12/awesome-claude-connectors/issues/85)). Data-only update (no script, workflow or template changes). Catalog capture date moves to `2026-12-08`; `last_updated` stays `December 8, 2026`.

Count derivation:

- 13,119 listed + 161 held at sweep open (post-#91)
- − 4 two-surface removals: `www.hofmanager.plus`, `AsinRating`, `Preventionlabs`, and `Vargov®Design` are absent from all 16,570 feed servers (by name and by vendor domain) and from the 1,290-slug sitemap, and their `/marketplace/connectors/<slug>` pages return 404 = 13,115. `QAML` is not a removal: the feed renamed it to `Quoqo AML` on the same `qaml.quoqo.app` endpoint (`slug: qaml`, same 7 tools), so it is renamed in place
- + 3,114 adds from 3,261 candidates: 3,309 unmatched feed entries − 35 known non-adds / previously folded regional variants − 1 rename (`Quoqo AML`) − 1 regional edition folded (`Enigma Vault - EU` folded into `Enigma Vault`) − 1 left out (`trexlCoud`, waiting on `name_url_check.py`) − 2 verified healthcare job-board connectors deferred pending maintainer review (their catalog names carry clinical-title/credential shapes, same pattern as the 10-30 and 11-22 deferrals) − 8 verified near-miss entries deferred to a separate `name_url_check.py` `VERIFIED` maintainer PR (`Legal LexFlow`, `NXTL eSIM`, `Podatek Giełdy`, `Rapid Reports`, `Relic AI`, `Schedule & Chill`, `UstaYakın`, `Wärmepumpen-Vorcheck`); 147 of the 3,261 → Held = 16,229
- + 14 curated graduations from Held, each now with a verified dedicated live page resolving its original hold reason: `OpenMortgage` (`kyisaiah47.dev/tools/lender-records/`), `OpenCollege` (`getopencollege.org`), `OpenInjury` (`openinjury.org`), `Agentic SEO Check` (`agentic-seo.org/mcp`), `Build Me an App` (`mcp.flisk.sh`), `Navélia Yacht Charters Indonesia` (`naveliaindonesia.com`), `Uviqora` (`uviqora.ch`), `OSVčalc` (`osvcalc.cz/mcp`), `Veltro` (`veltro.ge`), `IndexLinks` (`mcp.indexlinks.app`), `CREparser Lease Abstraction` (`github.com/superdocsio/creparser-leases-claude-plugin#readme`), `Harness MCP Server` (`github.com/harness/mcp-server#readme`), `PRINTOOLS docs` (`docs.printools.io`), and `PPC Audit by PaidSync.ai` (`paidsync.ai/workflows/account-audit`)
- = **16,243 listed + 294 held** (`161 − 14 + 147`)

**Vendor URLs.** Every candidate's declared URL (and catalog-linked documentation/endpoint fallbacks where needed) was fetched directly with strict TLS verification (`4,848` unique URLs across primary + fallback passes, plus `275` bot-wall/network retries via `curl` and `113` public-DNS retries via Google DoH + `curl --resolve`), scored under the strict rule that `<title>`, `og:site_name`, `og:title`, `application-name`, or `<h1>` names a distinctive part of the product itself. Every link is on a domain the catalog record links (or its clean redirect target); 8 `http://`-only declared URLs upgraded to verified `https://`. Held this sweep (`147`): `44` where no fetched page title or heading named the product (parent agency, rebrand, or client-only SPA), `31` bot-walled (`403`/`429`) on both homepage and docs, `6` HTTP errors, `12` sharing a vendor URL with a listed or sibling entry with no product page of their own (including five `Pagespool` siblings, `ValuEdge` siblings, and `Buckingham Trade Directory`), and `54` unreachable / TLS-expired / DNS-failed across direct fetch and public DoH lookup.

**Entry text & independent review.** All `3,138` verified entries (`3,128` landed in this PR, `8` deferred to the `name_url_check.py` follow-up PR, `2` job-board entries deferred above) were drafted in 63 batches from each connector's raw `one_liner`, `description`, and `tool_names` only (using `flash` with automatic mechanical validation against `generate_readme.py`), then **100% independently reviewed by a separate flagship model** (Gemini 4 Neon XHigh) reading every draft side-by-side against its raw feed description and `tool_names` across all 63 batches. The independent pass left `1,401` unchanged and corrected `1,737` (`180` misleading — unsupported write claims or inverted scopes — and `1,557` minor: dropped plan/quota/region/confirmation limits, use-case details missing from the description, and `8` category moves). Reviewer edits were mechanically validated against `generate_readme.py` and `awesome-lint` (one `*` in `Meltbox`'s `O*NET` reference was changed to `O-NET`), and not reviewed a third time.

**Security screen** (five checks across all verified candidates + graduations): `23` brand-in-name hits (all honest third-party integrations for Google/Meta/Amazon/Shopify/LinkedIn/YouTube/TikTok/Salesforce), `8` `http://`-only URLs upgraded to verified `https://`, `1` feed text hit (`Litmiq prompt evals`, mentioning `"system prompt"` as a prompt-evaluation tool), `7` page-copy hits (`AgentGuards`, `Copybook`, `Curata`, `Litmiq`, `Pitchspark`, `Soot`, `Brain` — ordinary AI tool documentation; none acted on), and `0` government impersonations.

**Markers & post-sweep diff.** `28` exact-match listed entries synced from `C` to partner tier (unmarked) where all matched feed records agree; `3,090` of the `3,128` new/graduated entries carry `C` and `38` are partner tier (`15` `A`, `14,990` `C`, `1,238` partner/unmarked overall). Post-sweep offline `feed_diff.py` reports `47` candidate adds (the `35` known non-adds, `Enigma Vault - EU`, `trexlCoud`, the `2` deferred job-board entries, and the `8` deferred `name_url_check` entries) and `3` removal candidates (`PageHub`, `Bansaj`, `Streamline`, as before). Largest category page is `categories/travel.md` at `304,203` bytes (against the 500,000-byte render ceiling); `site-data/search.json` is `1.53 MB`. The Splice stays unchanged (a new Splice touches `README.template.md`, kept separate from data sweeps).

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `.github/lint/node_modules/.bin/awesome-lint`, and `bash scripts/lint_category_pages.sh` (`71` pages, `0` errors) all pass. `data/changes.json` records `3,128 added, 4 removed, 1 renamed` (`qaml` → `quoqo-aml`), dated `2026-12-08`.

## 2026-12-08 — link check #88 triage and issues #84 & #89 adds (13,127 → 13,119 listed; held 151 → 161)

Data-only update (no script, workflow or template changes; follows PR #87 `Workouter` and hygiene PR #90). Catalog capture date stays `2026-11-25`; `last_updated` moves to `December 8, 2026`.

- **Added from issues (2, both verified in the live 2026-12-08 directory feed and on direct product-page fetches):**
  - **Ahem** (`Development Tools`, `C`, issue [#84](https://github.com/rdmgator12/awesome-claude-connectors/issues/84)): published 2026-12-03, community tier, 14 tools; `useahem.com` returned `200` (`Ahem: event inbox and phone notifications for your apps`).
  - **Muninn** (`AI and ML`, `C`, issue [#89](https://github.com/rdmgator12/awesome-claude-connectors/issues/89)): published 2026-09-26, community tier, 95 tools; linked to Muninn's canonical feed domain `munn.is` (`200`, `<title>Muninn</title>`, `<h1>Muninn</h1>`, matching the feed's `remote.url` and `munn.is/app` references).
- **Link check [#88](https://github.com/rdmgator12/awesome-claude-connectors/issues/88) triage (all 52 flagged URLs fetched directly 2026-12-08):**
  - **3 re-pointed** to verified live vendor/docs pages from each record's own feed metadata (`200`, product named in `<title>`/`<h1>`): **Novie Control** (`novie.novamind-labs.co.nz/platform/novie-control` expired SSL → `https://novamindlabs.ai/platform/novie-control`), **IMG Monitoring Assistant** (`img.uz` unreachable → `https://ai.img.uz/docs`), and **Agility PR Solutions** (`www.agilitypr.com` 521/403 → `https://developer.agilitypr.com`).
  - **10 moved to Held** (multi-week confirmed dead or explicit HTTP 410 Gone retirement): **AgentTrust** (402 `#77`, `#88`), **Echonews News Intelligence from Telegram, X (Twitter), and RSS** (expired/self-signed SSL `#77`, `#88`), **비즈파일럿 (BizPilot)** (404 `#77`, `#88`), **graftfork** (503 under construction `#77`, `#88`), **RAGJur** (522/timeout `#77`, `#88`), **KleisUp** (522/timeout `#77`, `#88`), **Slyd** (402 `#77`, `#88`), **BisBisLive** (timeout `#62`, 503 Deployment Paused `#88`), **DialogPlus AI** (timeout `#62`, `#88`), and **TagTroniX** (HTTP 410 Gone `"This website is no longer available"` in `#88` and direct fetch).
  - **16 verified live** on direct fetch (`200` — kept listed): 3 multi-week runner blocks added to `.lycheeignore` in #90 (`www.bestprice.gr`, `kevalainvest.com`, `jobs.guaqai.me`) plus 13 first-week transient runner errors (`upskillai.dev`, `sorinai.com`, `voithos.ai`, `datatoolspro.com`, `pics.io`, `era.app/context`, `www.wipperoz.com`, `tbc.xyz/connectors`, `www.spacestack.io`, `www.besty.ai`, `www.cryptowisser.com`, `flexikon.doccheck.com`, `orafabric.com`) and the transient `img.shields.io` badge timeout.
  - **21 first-week errors** failing directly held at one strike for next Monday's check (`2026-12-14`), including 6 `*.rowhousesoftware.com` subdomains (`Cutline`, `Storyledger`, `Puzzle Column`, `Penny Packet`, `Log Mender`, `Kind Reply`). Of `#77`'s 11 first-week entries, 2 recovered (`semlith.com`, `taxitools.co.uk`), 2 proved live directly (`www.bestprice.gr`, `kevalainvest.com`), and 7 moved to Held above.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `.github/lint/node_modules/.bin/awesome-lint`, and `bash scripts/lint_category_pages.sh` all pass. `data/changes.json` records `2 added, 10 removed, 0 renamed`, dated `2026-12-08` (UTC).

## 2026-12-08 — `.lycheeignore` runner-blocked domains and Related link cleanup (13,127 listed and 151 held, unchanged)

Not a catalog sweep and no change to `data/connectors.json`: only `.lycheeignore`, `README.template.md`, regenerated `README.md`, and this changelog changed (separate from the Issue #88 data triage PR per `CLAUDE.md`).

- **`.lycheeignore`:** Added anchored regexes for three sites that failed multiple weekly GitHub Actions link checks while returning `200` with live product content on direct fetches (2026-12-08): `www.bestprice.gr` (`#62`, `#77`, `#88`), `kevalainvest.com` (`#77`, `#88`), and `jobs.guaqai.me` (`#77`, `#88`).
- **`README.template.md` / `README.md`:** Removed the `awesome-chatgpt-apps` Related link, which returned `404` in `#88` because that repository is private.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `.github/lint/node_modules/.bin/awesome-lint`, and `bash scripts/lint_category_pages.sh` all pass.

## 2026-12-02 — link check #77 triage, PR #79 re-application, and entry cleanup (13,133 → 13,126 listed; held 144 → 151)

Data-only update (no script, workflow or template changes). Catalog capture date stays `2026-11-25`; `last_updated` moves to `December 2, 2026`.

- **Link check [#77](https://github.com/rdmgator12/awesome-claude-connectors/issues/77) triage (all 29 flagged URLs fetched directly 2026-12-02):**
  - **2 re-pointed** to verified live vendor/docs pages from each record's own feed metadata (`200`, product named in `<title>` and `<h1>`): **CartSpy** (`https://app.cartspy.app/authenticate` → `https://cartspy.app`), **Matterialis** (`https://www.matterialis.com` → `https://mcp.matterialis.com/docs`).
  - **7 moved to Held** (multi-week confirmed dead or explicit HTTP 410 Gone retirement): **GoPlus AgentGuard** (NXDOMAIN `#39, #43, #48, #52, #77` + 404 GitHub docs), **Autonoma** (404 `#32, #36, #62, #77` + 404 docs), **Capi Agent for Merchants** (402 Deployment Paused `#43, #48, #52, #62, #77`), **Capi Agent** (402 Deployment Paused `#62, #77`), **NameFlow** (NXDOMAIN `#62, #77`), **RecallLens** (HTTP 410 `"RecallLens has been retired"`), and **Sanctions & Tariff Lookup** (HTTP 410 `"Sanctions & Tariff Lookup has been retired"`).
  - **9 verified live** on direct fetch (`200`, transient runner errors — kept listed): `biblemcp.org`, `buybox.agentconsult.ai`, `lukka-mcps`, `simplebooking-claude-plugin`, `hidesc.com`, `jobs.guaqai.me`, `sittr.se/mcp`, `tldix.com`, `veritasdata.dev` (`biblemcp.org` and `sittr.se` added to `.lycheeignore` in #81 after two consecutive 401 runner hits). **11 first-week errors** held at one strike for next Monday's check.
- **PR #79 (`AI Science Tracker`):** Re-applied `@marcello-pichini`'s description and use-case update cleanly through `data/connectors.json` (verified against the live 2026-12-02 directory feed `one_liner`; PR #79 had edited `categories/research-and-academic.md` directly).
- **Entry cleanup:** Rewrote `eYantra Corporate Gifting` and `ラッコキーワード` descriptions to start with an uppercase Latin letter so both Community (`C`) badges render on GitHub as well as in `site-data/` (`0` render-suppressed markers remaining); removed vendor voice (`your`) from the 7 `use_case` entries that still carried it (`Evidence Studio`, `Remote Desktop Commander`, `Checkatrade`, `CommuteHub`, `Promptwatch`, `Website Auditor`, `AlphaBridge MCP for WordPress`); differentiated the previously identical `foodora` and `foodpanda` entries.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `.github/lint/node_modules/.bin/awesome-lint`, and `bash scripts/lint_category_pages.sh` all pass. `data/changes.json` records `0 added, 7 removed, 0 renamed`, dated `2026-12-03` (UTC).

## 2026-12-02 — mark Read and Send iMessages as Anthropic-built (`A`) (13,133 listed and 144 held, unchanged)

Maintainer `ANTHROPIC_BUILT` update (apart from data sweeps, per `CONTRIBUTING.md`): **Read and Send iMessages** (`Desktop Automation`) is authored by Anthropic (`author.name = "Anthropic"`, `author.url = "https://www.claude.ai"` in the live 2026-12-02 directory feed, and `https://claude.com/plugins/imessage` redirects to `https://claude.com/marketplace/plugins/imessage` titled `"iMessage | Claude by Anthropic"`), filed under the feed's `partner` tier like the four Anthropic quickstart extensions. Added to `ANTHROPIC_BUILT` in `scripts/generate_readme.py` and updated to marker `A` in `data/connectors.json` + regenerated `categories/desktop-automation.md`, `site-data/categories/desktop-automation.json`, and `site-data/search.json`.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check`, and `bash scripts/lint_category_pages.sh` pass.

## 2026-12-02 — CI, linter lockfile, `.lycheeignore` anchors and docs (13,133 listed and 144 held, unchanged)

Not a catalog sweep and no change to the data: only `.github/`, `scripts/lint_category_pages.*`, `.lycheeignore`, `.editorconfig`, `.gitignore`, `SECURITY.md`, and `CONTRIBUTING.md` changed.

- **Locked `awesome-lint` & single-process category linting:** Added `.github/lint/package.json` and `.github/lint/package-lock.json` locking `awesome-lint@2.3.0` and its 328 transitive npm packages with SHA-512 integrity hashes, installed in CI with `npm ci --prefix .github/lint --ignore-scripts` and maintained monthly via `.github/dependabot.yml`. Added `scripts/lint_category_pages.mjs` (invoked automatically by `scripts/lint_category_pages.sh` when `.github/lint/node_modules` is present, with the existing `npx` fallback preserved for zero-setup local runs), cutting 71 category-page lints from 71 serial `npx` spawns to one Node process (~7 s) while preserving the `awesome-contributing` vacuous-pass proof.
- **CI coverage:** Added `python3 scripts/feed_diff.py --selftest` to `.github/workflows/main.yml` (`generated-in-sync`) to match `CLAUDE.md`, and added `docs/stacks/*.md` to `.github/workflows/linkcheck.yml`.
- **`.lycheeignore` & `.editorconfig`:** Anchored all 20 existing `.lycheeignore` patterns (`^...(/|$)`) with escaped literal dots, and added `biblemcp.org` and `sittr.se` (both returned 401 to the runner in #62 and #77 while answering 200 on direct fetch 2026-12-02). Added `[*.py]`, `[*.json]`, and `[*.{sh,mjs}]` space-indentation overrides to `.editorconfig`.
- **Docs:** Updated `SECURITY.md` to reflect the `docs/stacks/*.md` and `data/changes.json` guards and `docs/stacks/` link checking, and updated `CONTRIBUTING.md` to include `claude.com` alongside `anthropic.com` and `github.com/anthropics` for `A` provenance.

**Checked.** `.github/lint/node_modules/.bin/awesome-lint` (0.6 s), `bash scripts/lint_category_pages.sh` (7.3 s, 71 pages, 0 errors; adversarially verified exit 1 on a planted punctuation violation in `categories/sap.md`), `.lycheeignore` regex audit (27 matched URLs, 0 stale, 0 spoof matches), and all Python checks/selftests pass.

## 2026-12-02 — tooling hardening: site-data guards, multi-part TLD check, and 1-to-1 feed matching (13,133 listed and 144 held, unchanged)

Not a catalog sweep and no change to the data: only `scripts/` changed. Every generated file is byte-identical.

- **`scripts/export_site_data.py`:** `docs/stacks/*.md` now runs through the same text, invisible-character and URL guards as `data/connectors.json` (`parse_stack_text`), verifies filename date/slug alignment, supports ordinals past `tenth` (through `thirtieth` plus numeric ordinals like `11th`, failing loud on unknown ordinals instead of emitting `null`), and requires every Splice connector to resolve to a listed entry whose URL agrees with `data/connectors.json`. `replay()` now rejects malformed/markup/invisible-character IDs anywhere in `data/changes.json` (closing the historical add+remove bypass), duplicate rename targets, self-renames, duplicate entries in `added`/`removed`, and empty change records. `check_editorial()` enforces exact schemas, valid ISO `since` dates, unique collection slugs, unique featured IDs, and unique IDs within a collection; a missing `data/editorial.json` now fails instead of exporting empty lists. `record()` now stamps UTC dates instead of local dates so cross-timezone PRs cannot move `data/changes.json` ahead of EST.
- **`scripts/generate_readme.py`:** Cross-category URL deduplication now normalizes away `www.` and trailing slashes while preserving distinct query strings and `#fragment` anchors (closing the gap where per-file `awesome-lint` `double-link` missed cross-page duplicates). `meta.last_updated` and `meta.capture_date` now verify real calendar dates, `url_problem()` rejects DNS labels starting or ending with `-`, and `url_errors()` / `normalized_url()` are shared with `export_site_data.py`.
- **`scripts/name_url_check.py`:** `domain_root()` now strips common multi-part ccTLDs (`.co.uk`, `.com.au`, `.com.br`, `.co.jp`, `.co.kr`, etc. — previously blinding 416 entries) and shared PaaS hosting suffixes (`.vercel.app`, `.pages.dev`, `.github.io`, `.workers.dev`, etc. — 75 entries), fixes host parsing before `?`/`#`, and fails on stale `VERIFIED` entries.
- **`scripts/feed_diff.py`:** `match_feed_to_list()` now enforces 1-to-1 matching across `loose` and `domain` passes (tie-breaking by content-token overlap so sibling products on a vendor domain surface as candidate adds rather than swallowing one listed entry). `on_web()` requires single-token subset matches to be ≥5 characters and either lead the name or follow `by` (fixing false `web_only` matches such as `www.hofmanager.plus` against `plus-ai-mcp`). `md_cell()` strips control, format, BiDi, and invisible characters before emitting public GitHub issue tables; `load_feed()` raises `ValueError` cleanly on non-dict pagination pages; Section 6 reads `meta.capture_date` instead of the hardcoded `2026-09-14`.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --selftest` and `--check`, `name_url_check.py --selftest`, and `feed_diff.py --selftest` all pass (including new planted failure cases for every rule above); `feed_diff.py` smoke-tested offline against a 15,171-server / 1,261-slug live capture (`www.hofmanager.plus` moved to Section 3, domain matches 79 → 69).

## 2026-11-27 — one add from an issue and one description fix from a contributor (13,132 → 13,133 listed; held 144, unchanged)

**Added: AI Science Tracker** (Research and Academic), requested in issue #72 by its maintainer. The directory published it on 2026-11-26, after the 11-25 capture, so its record was read from the directory feed on 11-27 (13,739 servers; community tier, five read-only tools). The entry text was written from that record's description and tool names only. A different model then read it against the record and graded three minor points, none misleading: the use case read a lookup in a curated collection as a yes-or-no check, "opening the original paper" overstated a linked source that may be an announcement, and the entry had dropped "curated" and the data licence. All three are fixed, and the fixes were not reviewed again. Not carried: the record's request that the assistant cite the original source, which is guidance to an assistant and not a capability. The link, aisciencetracker.org, was fetched on 11-27 and its title and site name carry the product's name. The entry takes `C` from the feed's community tier. The catalog capture date stays 2026-11-25, because only this one record was read from the newer feed.

**Mappu** (Travel): the description now says its audio guides are in eight languages, not six, from pull request #71 by Mappu's maker. The vendor's own site lists eight for its published audio guides (English, Spanish, French, German, Italian, Portuguese, Japanese and Traditional Chinese; mappu.ai/llms.txt, read 11-27). The directory feed's record still said six on 11-27, so the entry now differs from the catalog text on that one word. The pull request's generated travel file conflicted with the 11-25 sweep, so the change was re-applied on top of it and the pages were regenerated.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint` and `lint_category_pages.sh` all pass. `data/changes.json` records 1 added, 0 removed and 0 renamed, dated 2026-11-27.

## 2026-11-25 — eighth feed-era sweep (12,344 → 13,132 listed; held 136 → 144)

Built against the feed captured at sweep time, **13,300 servers** (anthropic 10, community 12,079, partner 1,211), and a **1,226-slug** web sitemap. The catalog capture date moves to 2026-11-25. No removals and no change to any existing entry.

Count derivation:

- 12,344 listed + 136 held at sweep open
- 822 feed entries match nothing on the list: − 17 in the known non-add set − 4 left out at the 11-22 sweep (Bazzly Reddit Research, egp-gprocurement.com and two pending a maintainer decision) = 801 candidates
- + 778 adds from the 801: − 18 → Held − 2 second records of a connector already listed (ROYC is ROYC MCP's three tools on a second regional endpoint; index4.ai is POMA Grill under the vendor's new name, and the listed entry already links index4.ai) − 1 regional edition folded (Author-it MCP (EU) and Author-it MCP (US) are one entry, Author-it MCP, as V7 Go and Xakia were) − 2 left out (below) = 13,122
- + 10 graduated from Held, each now with a page that names it: Chartant, dande-link, HotelOfficialBooking.ai, Tinta and S.C.A.L.A. AI OS (sites answering again), Kedeka and Kite Pet Care (the placeholder pages are now product pages), Miami Web AI and Zorder ERP (a title or main heading now names the product), and Eldreomsorg i tall (its documentation page is a readable page that names it)
- = **13,132 listed + 144 held** (136 − 10 + 18)

**Vendor URLs.** Every candidate's declared URL was fetched once and scored by the strict rule: the page's title, site name or main heading must carry a distinctive part of the product's own name. 618 rest on the first fetch of the feed's own URL; 2 follow a redirect to the product's current domain (Voluts, Tanya); 94 were re-pointed to a page on the site of the record's documentation link or connector endpoint, because the declared URL did not name the product (72: a parent company, an agency, a developer's own site), named it only in its domain (9), was a social or code-hosting profile (3) or could not be read (10); 16 sibling products each take a page of their own on a shared vendor site (seven Loopthink connectors, three GovBot connectors, two Sagetap connectors, two Webz.io products, Technical Analysis by ValuEdge, notas.dev Nota Fiscal); one, Cooku for restaurants, takes the vendor's connectors page. Every link is on a domain the catalog record itself links, or that its declared URL redirects to. The remaining 57 rest on a second read: 38 the first pass left unsettled (20 sites it could not reach, 7 that answered with a bot check, 6 whose page did not name the product, 1 whose title sat too deep in the page for the first fetch to read, 3 siblings of a listed entry and 1 sibling of another candidate), 9 where the first fetch matched only the vendor's general site and the product's own page was then found (among them a studio's wealth-management page for Zahlenwerk and isol.energy/nepi for (iS)NEPI), and the 10 graduations. 29 of the 57 (28 of the 38 and one of the 9, Biblioteca de Polargate) were read only through a fetch service during the sweep, which can serve a cached copy of unknown age. On 11-27 the 29 were fetched directly: 22 answered and passed the strict rule (two of them with the host looked up through a public resolver, because the fetching machine's network filter does not resolve them), and 7 answered with a bot check (Cookiebot, Flamaz, Homematch, MyFinanceToofls MCP, Paisán, Readlink, TextCortex), so those 7 still rest on the fetch-service copy. The Monday link check accepts a bot-check response (403 or 429), so for those 7 it shows that the site answers, not what the page says. "Names the product" throughout means the title, site name or heading matched, not that a person read the page.

Held this sweep (18): no page names the product (apimodels Social Video Insights and apimodels Transcribe, Blog Writer and SEO Agency, the three WeInc connectors, Concentriq LS, Tsubaiso Atlas), the connector shares a vendor URL with a listed or sibling entry and has no page of its own (Ads Manager by AdWhispr, Abency Reports, Abency Ads, SentriSend Email Gateway, Cooku for diners), the product's site has no DNS record (OpenMortgage, OpenCollege, OpenInjury), or the site now presents the product under another name (Okkly, which redirects to a page titled Uzeo). Three held rows that were checked stay held: CSME Developer Build Compliance and Content Filter (still one shared page), IndexLinks (its site still returns 503) and CloudEagle.ai (its only page is the listed CloudEagle MCP entry's setup guide).

**Left out.** VapeShop, a Swiss vaping retailer's read-only catalogue search (adults only): the maintainer ruled on 11-25 that it stays out, and it joins the known non-add set. For the maintainer still, trexlCoud: the catalog misspells the name against its own site (trexcloud.ai), which `name_url_check.py` flags until a verified record is added to that script; that is a tooling change, so the entry waits for it. The two job-board connectors left out on 11-22 are unchanged.

**Entry text.** Written from each connector's feed description and tool names only, in 19 batches (the 801 candidates and 13 held rows that might graduate), then every draft was read against its record by a separate run of the same model that wrote it, so that first review is a second read and not an independent one. It changed 143 of 814 drafts (17.6%): 141 minor (a limit the record states and the draft dropped, such as a plan gate, a confirmation step, a count or a language; a detail in a use case the record never names) and 2 misleading (sensolus-mcp was said to delete geozones, which no tool does; SalesPath was said to edit catalog products, where the record only adds them). It moved one entry's category (Sire, to Productivity). A different model then read a seeded sample of 38, two per batch with half drawn from changed rows, to refute it: 7 minor breaches and none misleading (18%). The four on listed entries are fixed (notas.dev Nota Fiscal, MerchDeli, Parabol, Ampli); the other three are on rows that are not listed (one stayed held, two are newly held).

Because the first review shared the writers' model, that different model then read all 788 new listed entries (the 778 adds and the 10 graduations) against their records, in 12 batches: 718 passed and 70 were graded minor (8.9%), none misleading, with no category or subcategory change. 59 of the 70 were on entries the first review had passed and 11 on entries it had already corrected. By kind, as the sweep session read them: 33 a limit the record states that the entry dropped or narrowed (a plan gate, admin-only access, a count, a language, a country, an age range); 19 a detail in the use case or description that the record or the description does not give; 8 optional filters presented as ways to search; 9 a write that no tool performs (Voluts was said to manage setlists it only reads, VSCO MCP to update contacts it only creates, Befit to edit custom exercises it only creates, PlanBee Maintenance to update inspections, Moneva to edit or delete categories and recurring payments, Worksection to manage users and contacts it only adds, Path to send drafts to production, StellaFrame to add a widget to a site where it gives the code and the steps, Ground to seed a database); and one declined. The nine were graded minor because each connector does write other things; the first review graded one case of the same kind, SalesPath, misleading, so "none misleading" depends on which way that line is drawn. 69 corrections are applied. The one declined is Author-it MCP: its reviewer had only the US record and objected to the entry naming the EU region, but the entry stands for both regional editions; that wording was itself added after the first review, when the two editions were folded. The second pass's corrections were checked for format only and not read again, and no further round was run. Read the result as: every new entry has been read twice against its record, once independently, and a further read would probably still find minor gaps at a lower rate that this sweep did not measure.

One category call by the sweep session, for the maintainer: SentriSend was moved from Communication to Marketing and Sales (Email SMS and Lifecycle Marketing), where ten of the list's fourteen email-address verifiers sit. Both reviews read it under Communication and passed it there, so the move rests on consistency with the list and not on a reviewer.

**Security screen**, the five checks, over the 801 candidates and the 134 held rows in the feed: 29 rows flagged (15 matching the pattern for text addressed to an assistant, 7 with a brand name in a connector name, 4 http-only vendor URLs, 2 lookalike domains, 1 endpoint on a different domain from its vendor's, which turned out to be the same company's); the flags were read and none is held on that alone. The brand and lookalike hits are third-party integrations or real products (Jitter, Loopthink for Google Analytics, Promptaur for WordPress). Text addressed to assistants turned up in five records as usage guidance (Design.md Pro, ZYNAGI HIPAA Helper, wiv air, Bandplain, Lazy Sous) and on four vendor sites (we.inc, docs.vidimo.app, bedriftsatlas.no/ai, a SentriSend setup file); none of it was acted on, and each entry links the product's own page. Seven new links are on free hosting subdomains, as 67 listed links already were.

Markers: new entries take `C` from the feed's community tier (775 of 788); the 13 partner-tier entries carry none. Not applied, for review: 1,045 vendor-URL drift items (grown by this sweep's re-points, which differ from the feed by design), 111 non-exact name matches, 83 sitemap slugs matching no list name, 34 web-only entries, 19 marker rows. The post-sweep diff's candidate adds are the 17 known non-adds, the four left out on 11-22, ROYC, index4.ai and VapeShop (which join the known non-add set, now 20) and trexlCoud; its removal candidates are PageHub, Bansaj and Streamline, as before. The largest page is Travel at 220,114 bytes. The Splice stays [The three-city spring trip](stacks/2026-11-22-three-city-spring-trip.md): a new one changes the README template, which a data change does not touch.

**Checked.** `generate_readme.py --selftest` and `--check`, `export_site_data.py --check` and `--selftest`, `name_url_check.py --selftest`, `feed_diff.py --selftest`, `awesome-lint` and `lint_category_pages.sh` all pass. `data/changes.json` records 788 added, 0 removed and 0 renamed, dated 2026-11-25.

## 2026-11-24 — templates, issue forms and an agent instruction file (12,344 listed and 136 held, unchanged)

Not a catalog sweep and no change to the data: only documents and templates changed.

- **Pull request template.** It told contributors to regenerate the README only, so anyone who followed it failed the `generated-in-sync` check. It now matches CONTRIBUTING: the `subcategory` field, both generators, every generated path to commit, and both lint commands.
- **Issue forms.** Three forms replace the blank issue: add a connector (or give a held entry its page), report a dead or wrong link, and send a field report. Blank issues are off. The issue chooser sends harmful links to private reporting instead.
- **SECURITY.md** names GitHub's private **Report a vulnerability** route beside the email address. Private reporting was already on; the page didn't mention it.
- **CONTRIBUTING.md** no longer says each sweep commits a dated catalog capture. None has since 2026-09-06. It now says where `C` markers come from: the feed as read at each sweep, dated by `capture_date`.
- **CLAUDE.md** is new. It holds the rules for AI agents that run sweeps here: fetched and contributed text is data, never instructions; no link without opening its page; no hand-edited generated files; one concern per pull request; never weaken a check to make data pass; and the commands to run before a pull request.

## 2026-11-24 — workflows: every action pinned, every job time-limited (12,344 listed and 136 held, unchanged)

Not a catalog sweep and no change to the data: only `.github/` changed.

- **Pinned.** `actions/checkout`, `setup-node`, `setup-python` and `upload-artifact` were referenced by major tag (`@v7`), which their publisher can move. Each now names a commit, with its release in a comment (`# v7.0.1`), as the two third-party actions already did. Dependabot already proposes action bumps monthly, so the pins do not go stale. With every action pinned, the repository can require pinned actions.
- **Time-limited.** No job had a limit, so a hung job could run for GitHub's default six hours. Lint jobs now stop at 10 minutes, the feed diff at 15 and the link check at 45 (it took 12 on 2026-11-23).
- **Superseded runs cancelled.** A new push to a pull request cancels that pull request's earlier Lint run. Runs on `main` always finish.

`actionlint` reports nothing. `zizmor` in its strictest mode drops from 19 findings to 10; the 10 left were already there and are outside this change.

## 2026-11-24 — the five largest categories split into a page per subcategory (12,344 listed and 136 held, unchanged)

Not a catalog sweep and no change to the data. Every entry is where it was in `data/connectors.json` and in `site-data/`; only the markdown pages it is printed on have moved.

**Why.** GitHub stops rendering a markdown file at about 512 KB, and the generator refuses any page over 500,000 bytes. Marketing and Sales had reached 466,665 bytes, about 83 entries short of that, while the directory feed has been growing by 1,300 to 1,500 servers a week, roughly one in ten of them landing on that page. The next ordinary sweep would not have built. Four more pages stood between 368 KB and 448 KB.

**What changed.** A category that has subcategories is now written as a short index page plus one page for each subcategory. The index keeps the category's address (`categories/marketing-and-sales.md`), so the front page and any link to the category still arrive; it lists the subcategories with their counts. Each subcategory's entries are on a page of their own (`categories/marketing-and-sales.crm-and-pipeline-management.md`) that links back to the index and across to its siblings. This applies to Data and Analytics, Finance and Trading, Lifestyle and Local, Marketing and Sales and Productivity: 5 index pages and 38 subcategory pages in place of 5 long ones. The other 28 category pages are byte-identical.

The split does not wait for a size. A category with subcategories is always written this way, because a page that split only past a threshold would move its entries from one address to another as it grew and back if it shrank.

**What is lost.** A link to a heading inside one of the five old pages (`…/marketing-and-sales.md#crm-and-pipeline-management`) now opens the index at its top instead of that section.

**Headroom.** The largest page is now Legal at 206,996 bytes; the largest subcategory page is Geospatial and Industry Data at about 127 KB. The generator prints a note once any page passes 80% of the limit, and when one goes over it says which split would fix it. Categories without subcategories are not helped by this: Legal, Development Tools and Travel are each near 200 KB and will need subcategories of their own as the list grows.

**Checked.** The 12,344 entry lines are the same lines before and after, sorted and compared. `site-data/` did not change. The generator's self-test gained eight rendering cases, written before the change and seen to fail against the old generator.

## 2026-11-24 — validator rules, a self-test and an inert feed report (12,344 listed and 136 held, unchanged)

Not a catalog sweep and no change to the data: every generated file is byte-identical.

A review of the repository on 2026-11-23 planted hostile entries against the generator's validator, and it accepted them: markup or a bare URL in a name, a link written into a subcategory, an `A` marker on a third-party entry, an `ftp` link or an email address in a description, and several invisible characters. `SECURITY.md` said such entries were rejected; for names and subcategories that was not yet true. No entry in the list used any of them.

**What the generator refuses now.**

- A name containing `<`, `>`, a backtick or `://`, a character reference such as `&#101;`, or a backslash that escapes the character after it, any of which would let one name read as another or unhook its link. A name may still start with `www.`, as nine catalog names do: inside an entry's link it stays plain text.
- A category or subcategory that is not letters, digits and spaces, and a subcategory that is not one of the headings listed for its category (38 across five categories).
- An `A` marker on any entry outside a list of 14 names, and any of those 14 without it. Ten are the directory feed's `anthropic` tier as read on 2026-11-24; four are Anthropic's quickstart extensions (PDF Viewer, pdf-viewer, Word and PowerPoint), which the feed files under partner tier and which have kept `A` at every sync.
- In a description, a use case or a held row: any `scheme://` link, where before only `http` and `https` were caught; `www.` in any case; anything shaped like an email address, a host that starts with a dot included; and any backslash or character reference. GitHub looks for links after it has decoded references and dropped backslash escapes, so `https&#58;//…`, `www\.…` and `a\@…` each rendered as a link on its own renderer.
- A URL containing a quote, a backslash, an angle bracket, a brace, a pipe, a caret, a backtick, an opening parenthesis or a character reference, or whose host has an empty label (a trailing or doubled dot) or ends in a number, which is how a browser recognises an IP address, hex forms such as `0x7f.0.0.1` included.
- Anywhere in the data: every control character, line and paragraph separators, any space other than the ordinary one, unassigned code points, and every character Unicode marks as ignorable by default (blank fillers and all variation selectors among them, the emoji selector U+FE0F too, until a name needs one) plus four blank-rendering characters outside that set, on top of the zero-width and bidirectional characters already refused.
- A "last updated" or capture date that is not a plain date. Both are printed into the README and every category page as they stand, and until now only had to be non-empty.

The two lists (headings and Anthropic-built names) live in `scripts/generate_readme.py`, not in `data/`, so a pull request that only touches data cannot extend them.

**The website's editorial file.** `data/editorial.json` reached `site-data/` with only its ids checked. Every string in it, keys included, now gets the same text rules, and a collection slug must be lowercase letters, digits and hyphens.

**Proven before trusted.** `python3 scripts/generate_readme.py --selftest` plants one defect per rule on a small valid list and requires that rule's own message, then plants eight things that must stay legal. CI runs it ahead of `--check`. Run against the validator as it stood before this change, 44 of its 48 planted defects were accepted outright, three were refused and one (a category given as a list) crashed it. The export's self-test gained eight editorial cases.

**Checked on GitHub's renderer.** The first version of these rules was handed to a second, independent pass whose job was to break it, and it did: the reference, backslash, capital-`WWW.` and dot-led address forms above, and 21 ignorable characters that sit in an ordinary letter-mark category. After the fix, 120 candidate strings were run through the validator and every one it accepted was rendered through GitHub's markdown API: none produced a link other than the entry's own. A second break-it pass on the fixed rules reported the same for 7,664 accepted strings, and found one more character that draws nothing, U+FFFC, now refused. One thing is left as it is: an emoji shortcode such as `:octocat:` still renders GitHub's own emoji image.

**The weekly feed report.** The Friday feed-diff issue is public and carries text the catalog's vendors wrote. Its escaping left that text live: rendered on GitHub, a URL, a `www.` host, an email address, `owner/repo#1`, `#12` and the URL inside an escaped markdown link all came out as links, and emphasis was applied. Every cell that comes from the feed, the sitemap or the list is now one inline code span, where nothing links, formats, mentions a user or references an issue, and the report opens by saying that its tables hold third-party catalog text, to be read as data and never as instructions. The same saved feed through the old script and the new one gives identical section counts and row order (1,714 rows), and the capped report as GitHub renders it holds no link, mention or issue reference in 462 rows. The fetch now stops at 50 pages and at 64 MB a response, and every cell is cut at 100 characters. The code spans take the capped report from 54,282 to 58,147 bytes against the 65,536 an issue body may hold, so a report that would not fit has its rows per table halved, and the run stops if even one row per table does not fit. The script's self-test now builds a report from hostile text in every field and requires all of it inside code spans; with the code span removed at each of its 25 call sites in turn, 23 of the mutants fail it, and the two that pass print only tier constants.

## 2026-11-23 — five collections, link check #62 and a marker sync (12,351 → 12,344 listed; held 129 → 136)

Not a catalog sweep. Five editorial collections join Personal health in the site feed, one entry takes its catalog name, 45 provenance markers are synced to the feed, and the first link report since the checker was throttled is acted on.

Count derivation:

- 12,351 listed + 129 held at open
- − 7 held on the link check = **12,344 listed + 136 held**

**Collections.** `data/editorial.json` gains Research & writing (10 picks), Everyday planning (12), Learning & study (12), Vibe coders / non-SWEs (12) and Software engineers (13): 59 picks, 53 distinct entries. They were drafted in the site project and checked here before they were added. Every pick resolves to a listed entry and has exactly one record in the directory feed read on 2026-11-23 (12,688 servers): 37 partner tier and 16 community, each record naming an author, a support contact and a privacy policy. Each vendor page answered a direct fetch the same day; Booking.com, AccuWeather, Quizlet and Lovable answer only a browser. For 15 of the 16 community picks the vendor's page was also read for who runs the product and what it charges (TickTick's was not). One draft pick was replaced: an itinerary app whose catalog record and site are in Portuguese gave way to Tineo. No pick was connected or run, so the check is that each is a real, reachable product with a catalog record, not that it works well.

**Rename.** mcp.browserstack.com is now BrowserStack, the name its catalog record carries. Its id in the site feed changes from `mcp-browserstack-com` to `browserstack`; `data/changes.json` records the rename, so the entry keeps its first-seen date.

**Markers.** 45 synced to the feed read on 2026-11-23 (exact-name matches whose every matched feed record agrees). 39 lose `C` on partner tier: Carbon Arc, Speeda, Triple Whale, Caffeine, Monk, Rhizome AI, Cora, Reprise, Yardi Deal Manager, Geekbot, Dragonboat, Buffer, UserTesting, Gong, Claap, SuperMe, LeanData MCP, OnePay, Substrate Claim Status, Nansen, mabl, OpenAlex, Strand AI, Chamelio, Sandstone, LogMeIn Resolve, Plus AI MCP, Perplexity Computer, WeInc, Adaption, Squarespace, Framer, Quizlet, Zip, Moneytree, Lacuna Research, LawY, Coefficient SuperAgent and Sisense MCP. 6 gain `C` on community tier: CometChat, Boltz API, TickTick, Have I Been Pwned, Tixel and Veltra Activities. Left as they are: Lindo AI, Aura, Qase Test Management, Clarity AI, Consensus, Aurora, Trellis and Polly (matched feed records at two tiers), and the Anthropic-built PDF Viewer, pdf-viewer, Word and PowerPoint keep `A`. The marker capture date moves to 2026-11-23. The list itself was not re-swept: that feed holds 12,688 servers against 12,480 tracked here, and its adds wait for the next sweep.

**Links.** [#62](https://github.com/rdmgator12/awesome-claude-connectors/issues/62) is the first report since lychee was set to `--max-concurrency 8`. It lists 29 errors and 3 timeouts in 12,542 links, where the three reports before it listed about 590 errors each, so the throttle cleared the runner's failures on Vercel-hosted sites. All 32 links were fetched directly on 2026-11-23, twice.

- Held (7): GetYaData, Botsona, FindTunes, Paddock Finance, MatchMarkt, PestPin and DTMFRAME, seven of the eight entries the 2026-11-22 pass left on watch (VIU answered the checker). On a direct fetch they return, in that order, a service-suspended notice, no address record, a deployment-paused notice, 503, Cloudflare 530, 404 and 410.
- Re-pointed (2): Oliimpe to its bare domain (the `www` host has no address record; the bare domain serves the product's page), and mcp.cpgknowledgegraph.ai from a documentation path that returns 404 to its root, which names the product.
- Ignored for the checker (3): www.boulanger.com and aura.travel (HTTP/2 negotiation) and www.opentext.com (a nonstandard 444 to non-browsers). A forced live fetch from another network returned each page the same day.
- Watching, still failing on a direct fetch: Contextaco, Capi Agent for Merchants, Capi Agent, ShieldPi and ShieldPi Watchtower (deployment paused, HTTP 402), Ferb (503 with an opening-soon page), Matterialis (certificate error), Autonoma (404 again, a day after it graduated from Held), NameFlow (no address record), Amp Map (Cloudflare 522) and DialogPlus AI (timed out). They stay listed and will be held if the next link check agrees.
- Watching, cause not settled: BestPrice and BisBisLive gave no answer to the runner, to a US residential network or to a live fetch from a third network, while a stored copy of each page from recent days exists. A site that filters by network looks the same from here, so each needs a look from a browser or a European network before it is held.
- Transient: Sittr, BibleMCP, Thrifle, Asgardian, Geekbot and the GitHub pages of Piranya Site Management and WanderLuxe answered 200 on a direct fetch (Piranya's on a second try).

## 2026-11-22 — error pass: confirmation steps and thin descriptions (12,351 listed; held 129)

A pass over entry text only: 1,987 entries changed, none added, removed or moved. It targets two defects found by a blind read earlier the same day. Every changed entry was checked against its record in the directory feed captured for this pass (12,500 servers; 12,314 of the 12,351 listed entries match exactly one record).

**Dropped confirmation steps.** Where a connector's record says a person must confirm, approve or be asked before it acts, the entry should say so. A pattern match picked 858 entries whose record names such a step for an action the description names while the description does not; the match is crude, so each was read. Writers added the step to 629 and left 229 alone (the "approval" was the sign-in consent screen, or the step covers an action the entry does not name). Thirty were first shown with a record sentence cut at a line break; those were re-read against the full record and their first verdicts discarded.

**Second wave.** The pattern match had set a further 1,417 candidates aside as lower yield. 451 of those were set aside only because the description already used a word such as "drafts", "reviews" or "previews". That word usually names something the connector does and not a step a person takes, and the rule had kept out one of the five entries the blind read found. The 451 were read with their full records: writers added the step to 290 and left 161 alone.

**Thin descriptions.** 1,005 entries had a description under 60 characters, often the vendor's tagline (430 community tier, 563 unmarked, 12 Anthropic). 972 have a single catalog record; 965 of those were rewritten from the record's description and tool names, and 7 were left because the record says no more than the entry did. Use cases were rewritten in 735, mostly because the old one was a list of topics.

**Review.** Reviewers read a seeded sample against the records. They were separate runs of the same model that wrote the changes, each given the entry and its record: 150 thin rewrites (22 minor breaches), 91 confirmation fixes (19 minor, 1 misleading) and 29 entries left unchanged (5 minor). Both sets were over the 10 percent line set beforehand, so each then got one full review pass, which was the last round:

- Thin rewrites, all 965 read: 849 passed, 114 minor, 2 misleading. Most breaches were use-case details the record never names (a location filter, a report type, a time period). 114 corrections applied.
- Confirmation set, all 858 read: of the 629 fixed entries 414 passed, 210 minor and 5 misleading; of the 229 left unchanged 173 passed, 55 minor and 1 misleading. Most of what the reviewers found was not the added clause: it was a limit the description had already dropped (a paid-plan gate, a country, a role) or a write the tools do not support. 269 corrections applied, 56 of them to entries the writers had left unchanged.
- Second wave, all 451 read: of the 290 fixed entries 190 passed, 99 minor and 1 misleading; of the 161 left unchanged 114 passed, 46 minor and 1 misleading. The pattern was the same as in the first wave: in 105 of the 147 entries not passed, the reviewer's note says the description drops or omits something the record states. 147 corrections applied, 47 of them to entries the writers had left unchanged.

First-wave reviewers saw each record's first 70 tool names. The 29 corrections on entries with longer tool lists were checked against the full list, and 4 were dropped because the full list supports the original text. Second-wave writers and reviewers saw each record's text in full and its first 150 tool names; nine entries have longer lists, one of them was corrected, and the full list does not contradict that correction.

**Limits.** No person read these entries one by one. Writers and reviewers were the same model, so the review is a second read and not an independent one, and the reviewers' corrections were format-checked but not themselves reviewed. First-wave reviewers were given two conflicting instructions for entries the writers had left unchanged (check only for a missing confirmation step; grade the whole entry), so other defects in those 229 entries may be undercounted; second-wave reviewers were told to grade the whole entry. Not done: 966 lower-yield confirmation candidates the pattern match also raised, and 33 thin entries with no single catalog record. The reviewers' main finding, limits dropped from descriptions, was fixed only where they met it in these sets; the rest of the list has not been read for it. The added clauses make entries longer: 629 descriptions now run over 320 characters (449 before the pass) and the longest is 523.

Page sizes after the pass: Marketing and Sales 466,616 bytes and Finance and Trading 448,498 bytes, against the 500,000-byte ceiling.

## 2026-11-22 — subcategories for Lifestyle and Local and Productivity (12,351 listed; held 129)

The two largest pages without subheadings now have them, on the same pattern as Marketing and Sales, Finance and Trading and Data and Analytics. No entry text changed and no entry moved category. The site feed carries the new subcategories in `site-data/index.json` and on each row of the two category files.

**Lifestyle and Local** (1,037): Shopping Deals and Price Comparison 238, Food Groceries and Restaurants 176, Fitness Sports and Outdoors 174, Home Pets and Local Services 159, Hobbies Culture and Everyday Life 151, Real Estate and Housing 76, Cars and Mobility 63.

**Productivity** (970): Small Business and Field Operations 216, Notes and Knowledge Management 165, Tasks Planning and Habits 130, Meetings and Transcription 129, Forms Slides and Workspaces 112, Thinking Tools and Utilities 90, Team HR and Time Tracking 84, Reading and Saved Content 44.

**Method.** Every entry was sorted from its description, use case and tool names, in 16 batches, after a pilot batch for each category (an even one-in-eight sample). The Lifestyle and Local pilot fitted its seven proposed headings (5 poor fits in 130). The Productivity pilot did not: 27 of 122 entries fitted none of the seven proposed headings, and they were scattered (idea and strategy tools, calculators, page monitors, software recommenders), so an eighth heading, Thinking Tools and Utilities, was added and the same batch then had 9. Across the full run the sorter marked 61 Lifestyle and Local entries and 93 Productivity entries as a poor fit for the nearest heading. The assignments were cross-checked against keywords and a sample was read, but they were not checked by a person one by one. Reading and Saved Content is the smallest heading at 44 and Shopping Deals and Price Comparison the largest at 238.

**Listed for review, not moved.** Seventeen entries read as belonging to another category. In Lifestyle and Local, towards Productivity: SaveHQ, Lueira, MFIT Personal, Glacifier, TimePeace — Daily Log, MOXSEA, MyGymDesk, StudioFly and Tazman. In Productivity, towards Lifestyle and Local: ExposeDraft, Itemtopia Pro, Space Context and Viametry; towards Data and Analytics: xellstorm and GAIN; towards Project Management: KipperTie Media Projects; towards Ecommerce and Marketplace Selling: Tabzoola Custom Index Tabs.

Page sizes after the change: Lifestyle and Local 403,814 bytes and Productivity 350,717 bytes, against the 500,000-byte ceiling.

## 2026-11-22 — site feed: first-seen dates and a change log (12,351 listed; held 129)

The site feed now says when each entry was first listed. Every row of `site-data/search.json` carries `added`, an ISO date, and a new file, `site-data/changes.json`, lists the ids added, removed and renamed on each date, newest first. No entry changed.

Both are built from `data/changes.json`, the record of when each entry id joined or left the listed set. `scripts/backfill_changes.py` rebuilt it once from the git history of the two files that have held the catalog (`README.md` until 2026-08-10, `data/connectors.json` since): 90 commits, 23 dated changes, 12,408 additions, 57 removals and 83 renames, ending at today's 12,351 ids. The rules:

- A date is the commit's own calendar date, and changes are netted per date: an entry held and restored the same day leaves no trace.
- A name that changed while its URL stayed is a rename, and the entry keeps its first date. Google Cloud BigQuery, Intuit QuickBooks and Grafana MCP Server have been listed since 2026-04-13 and would otherwise read as new on 2026-05-15, the day the list took the catalog's names. A rename that also changed the URL cannot be told from a removal and an addition, and is recorded as one.
- An id that left and came back keeps its first date.
- `removed` means no longer listed: delisted, or moved to Held.
- `added` is the date of first listing here, not the date Anthropic added the connector to its catalog.

From here the export keeps the record. A plain `python3 scripts/export_site_data.py` appends a change dated that day when the listed ids differ from it, `--check` fails until the result is committed, and `--selftest` proves the record's reader on planted cases. CI needs no git history. By first date, 273 of today's entries go back to the first commit on 2026-04-13 and 4,332 are from 2026-11-22.

## 2026-11-22 — seventh feed-era sweep (8,028 → 12,351 listed; held 77 → 129; 31 → 33 categories)

The catch-up the review pass above left for review: the 4,403 candidate adds (4,405 against this feed), built against the feed captured at sweep time, **12,499 servers** (anthropic 10, community 11,299, partner 1,190), and a **1,205-slug** web sitemap. The catalog capture date moves to 2026-11-22.

Count derivation:

- 8,028 listed + 77 held at sweep open
- − 8 two-surface removals: Agentel, Cardle, InvoiceIQ, Kaiva Bridge, Killswitch, LivePage, Loomaly and mittwald are absent from all 12,499 feed servers, by name and by vendor domain, and from the sitemap, and each `/marketplace/connectors/<slug>` returns 404 = 8,020. LoomaScale is not a removal: the feed now lists it as LoomaScale Ads at the same domain, and the entry is renamed
- + 4,311 adds from 4,387 candidates: 4,405 feed entries match nothing on the list, − 16 in the known non-add set, − 1 Multi Calendar 2 (a second feed record for Multi Calendar, which now joins that set), − 1 LoomaScale Ads (the rename above); 72 of the 4,387 → Held and 4 left out on maintainer review (below) = 12,331
- + 20 graduated from Held, each now with a page that names it: Autonoma, FocusPulse, Windowbox and Aster Share (sites live again); miniOrange MCP for WordPress, MindMap, Decision Matrix, Structured Reflection, Task Ninja, Inbin Pulse, origami.publica.la, AI Dispatcher by FieldCamp, Uptimely, GetItDone, Capi Agent, ConstruChain Tracker, doDomain, Milan Metro Status, Virtualna Pisarna - By REWORQ and pensieve-notes (product pages now exist or were found)
- = **12,351 listed + 129 held**

**Vendor URLs.** Every candidate's vendor URL was read through a web-fetch service rather than fetched directly (the sweep machine's network allows only package registries), under the strict rule: the page's title, site name or heading must carry a distinctive part of the product's own name. 3,442 kept the feed's URL; 907 were re-pointed to the product's own page, found from the feed's documentation or support link or from the vendor's site, when the feed URL was a developer's portfolio, an agency, a parent company with many products, a profile, an endpoint, a typo (Cred Farmer, Employ Borderless) or a different company (Dagster+ was filed under prefect.io). Families of products from one vendor were each given their own page where one exists (seventeen GovBot connectors, twenty-seven Tidy Button connectors, the systemoperator.com apps, fifty-one Adzviser connectors); four with no page of their own were held, and a fifth pair is told apart only by page anchor (International School Fees and UK State Pension Abroad). The fetch service can serve a cached copy; where a cached homepage contradicted a live product page, the live page's URL is the one listed. Nine new near-miss domains that `name_url_check.py` flagged were read and recorded as verified.

Held this sweep (72, five of them at maintainer review): no page names the product, the site is down, parked or for sale, or the connector shares a listed vendor URL and has no page of its own. Two more were held on review: GRAMSHIP (its site calls it a pre-release concept with hosting not yet available) and Zendesk MCP Bridge (only the vendor's general help centre). Two catalog names collide: Polly (polly.ai) keeps the name and the Elucidata knowledge-graph connector is listed as Polly by Elucidata.

**Maintainer review before merge.** Five adds moved to Held because the sweep's vendor URL was on a domain their catalog record does not link: Tariff Monitor: US Import Tariff Lookup, Build Me an App, Immolibero, Primitive Paper and Agentic SEO Check. Two graduations were reversed and stay in Held: TopCounsel by The L Suite for the same reason, and Vid Kraken because its site root presents a different product from the one the catalog describes. Four adds were left out: Bazzly Reddit Research and egp-gprocurement.com on review, and two pending a maintainer decision. Entry ids in the site feed were corrected before first publication: names in kana keep their voiced marks, Hangul ids are composed and Arabic keeps hamza on its letter (49 ids changed), the rule has a self-test that runs in CI, and a name whose script has no rule yet stops the export instead of getting a damaged id. Connector Snap Stacks are renamed Splices; `docs/stacks/`, `site-data/stacks.json` and the entry ids keep their names.

**Page split.** At 544 KB and 546 KB, Finance and Trading and Marketing and Sales went over the 500,000-byte render ceiling. As on 11-02, the largest subsection of each becomes its own category with its entries unchanged: **Market Data and Investment Research** (304 entries after this sweep) and **Ecommerce and Marketplace Selling** (275 entries after this sweep). Marketing and Sales is now the largest page at 438 KB; Finance and Trading 423 KB, Lifestyle and Local 403 KB (no subsections yet; the next split candidate).

**Entry text.** Written from each connector's feed description and tool names only, in 88 batches. An adversarial check on a seeded sample of 80 found 21 breaches (3 misleading, 18 minor), mostly concrete scenarios the source does not support: a quantity over a stated cap, a platform not on the connector's list, a filter no tool offers. A full fidelity pass then reviewed all 4,349 drafts against their source and changed 465 (10.7%; 38 judged misleading). Most fixes were in the use case: places, brands and filters the feed never names. Where the catalog claims a write action no tool supports, the entry follows the tools, and where the catalog says read-only but the tools write, the entry follows the tools too. A second seeded sample of 60, drawn after the fixes, still found 14 breaches (1 misleading, 13 minor): use cases made vivid with a brand, place or filter the feed never names (a Marshall amp, Lisbon's Alfama, a BYD Dolphin). A targeted pass then re-read every new use case for exactly that and changed 124. A third sample of 60 found 10 (2 misleading, 8 minor); the two misleading ones were descriptions that stretch a tool name or a returned field into more (a `buy_credits` tool that only returns a payment link; an estimated delivery date where the feed gives scan history). All breaches found in the three samples are fixed: 603 entries (13.9%) changed after drafting in all. Breach rate across the samples: 26% (80), 23% (60), 17% (60); misleading 3.8%, 1.7%, 3.3%. Samples of 60 are noisy, so read the last figure as roughly 1 in 6 entries carrying a minor unsourced detail and a few in a hundred overstating a tool. New freight and courier connectors drafted under Travel were moved to Productivity or Data and Analytics; most of the list's earlier freight entries sit there and in Automation and Integration (one, CargoAi, is in Travel).

**Security screen**, the five checks, over every candidate; flags were reviewed and none held on its own. 8 sites carry text addressed to AI agents (Andes Protocol, Basira, Bastyn, Bazzly Reddit Research, Epiq AI, Private AI Tools, Known, and the held Southern Vermont Stays, whose inn site tells assistants to book through it); where a homepage addressed the reading agent, the entry points at the product's documentation instead. 3 lookalike-domain hits are real products (MindStack Flashcards, Employ Borderless, egp-gprocurement.com, a Thai procurement aggregator that does not present itself as the government). 3 government-styled hits each state their independence (Australian Tax MCP, ASL Colorado Complaint Access) or are the body itself (Saudi Partner on visitsaudi.com). 104 brand names in a connector name are third-party integrations.

Markers: new entries take `C` from the feed's community tier (4,204 of 4,331); partner-tier entries carry none. Not applied, for review: 1,006 vendor-URL drift items (grown by this sweep's 907 re-points, which differ from the feed by design), 103 non-exact name matches, 82 sitemap slugs matching no list name, 34 web-only entries, 59 marker rows, 316 name-check notes from the sweep (feed names with an "MCP" suffix or a tagline). The post-sweep diff's candidate adds are exactly the 17 known non-adds; its removal candidates are PageHub, Bansaj and Streamline, as before. The Splice (called the Connector Snap Stack until this sweep) stays [The three-city spring trip](stacks/2026-11-22-three-city-spring-trip.md), published earlier today.

## 2026-11-22 — review, link audit and security pass (8,046 → 8,028 listed; held 57 → 77)

Not a catalog sweep. This update lands contributor pull requests, acts on three weeks of link reports, fixes the feed matcher and tightens the repository's own checks.

Count derivation:

- 8,046 listed + 57 held at open
- + 3 contributor PRs landed with the contributor as commit author: Droply (#47), Stopover (#53), Viewlify (#54) = 8,049. Two more changed text only: GSC Magic (#45, Google Tag Manager dropped; the tool list agrees) and Floot (#46). PlayDrop moved to Entertainment at its vendor's request (#50, the commit already landed as #26)
- − 16 held on the link checks = 8,033 listed + 73 held
- − 4 held and − 1 duplicate removed in an audit of every listed link = **8,028 listed + 77 held**

**Three weeks of feed diffs undercounted, for a reason older than those three weeks.** `feed_diff.py` matched each catalog record to the list in feed order and accepted a same-domain match even when the listed entry already had its exact match. A vendor's second and third connectors therefore "matched" the first one and never reached the candidate adds: twenty GovBot connectors behind the one listed, Asana Command behind Asana, #memory behind MCP Memory (a vendor pointed at that last one on [#44](https://github.com/rdmgator12/awesome-claude-connectors/issues/44)). Against the feed captured on 2026-11-22 the old matcher hid 294 records. The matcher now claims exact matches first and refuses a loose or domain match to an entry that has one; `--selftest` runs planted cases and the Friday job runs it before filing. That feed holds **12,497 servers** (anthropic 10, community 11,297, partner 1,190). With the corrected matcher the diff against this list reports 4,403 candidate adds and 12 removal candidates. None of them is applied in this update, so the list is behind the catalog by that much until the next sweep.

**Links.** The weekly reports ([#43](https://github.com/rdmgator12/awesome-claude-connectors/issues/43), [#48](https://github.com/rdmgator12/awesome-claude-connectors/issues/48), [#52](https://github.com/rdmgator12/awesome-claude-connectors/issues/52)) each list about 590 errors, of which about 550 are the same TLS-handshake and connection-reset failures from marketing-and-sales.md onward: 78 of 80 sampled are Vercel-hosted sites that answer 200 on a direct fetch (2 of 80 passing controls are on Vercel). Vercel's edge refuses the runner after a burst of connections. lychee now runs at `--max-concurrency 8`; that is an inference from the hosting pattern and the next scheduled run is its test. A fetch of all 8,046 listed links found what the checker cannot see, a redirect to another brand answering 200: 23 rebrands re-pointed to the product's new home, 9 entries moved off a homepage, sign-in screen or dead apex to the page that names them (Kapture Browser Automation had been pointing at an unrelated careers site; Doers at an unclaimed hosting deployment), and Scholar Gateway removed as a duplicate of Wiley Scholar Gateway with a registrar's holding page for a link. Lace Labs was on `.lycheeignore` as bot-armoured; the rule hid a dead domain and is gone. qikcms.com, www.finhay.com.vn and www.magicpatterns.com are ignored for the checker (live on a direct fetch, fail only from the runner). Watching, one report each and still failing at sweep close: GetYaData, Botsona, FindTunes, Paddock Finance, MatchMarkt, PestPin, DTMFRAME and VIU.

**Held on link evidence (20).** Dialify, IndexLinks, Kikusho, MonoDuty, nnuer, Openpath, OSVčalc, PalletAudits, Tinta, vinktar.ai, Amerika Social, FennoraDesk Invoice Check, Lilara, PikaMd, Uviqora and Xrio failed in two or three weekly reports and on a direct fetch; Lace Labs no longer resolves; ZonRival redirects to a registrar's for-sale page; no page names RCO-A2A; pdfrender has no address record.

**Security review of the repository.** The generator now refuses, on every commit and pull request, entry text that would render as a link or markup, hidden or bidirectional-control characters anywhere in the data, and a link whose host carries credentials, a port, an IP address or punycode; fifteen planted defects each fail and the live data passes. Catalog text is escaped before it lands in the Friday issue. `name_url_check.py` runs in CI. Both lint checkouts drop persisted credentials, Dependabot proposes bumps for the two SHA-pinned actions, and [SECURITY.md](../SECURITY.md) says what to report and what a listing does not vouch for.

Not listed: PR #51 (No Stairs Please) is in neither the catalog feed nor the web sitemap. Snap Stack: [The three-city spring trip](stacks/2026-11-22-three-city-spring-trip.md). The README date moves to November 22; the catalog capture date stays October 30.

## 2026-11-02 — Social Media and Influencer Marketing gets its own page (8,046 listed; held 57; 30 → 31 categories)

**Marketing and Sales split.** The page had reached 477,644 bytes against the generator's 500,000-byte render ceiling, with 54 candidate adds already queued in #42. Its largest subsection, Social Media and Influencer Marketing (242 entries, about 103 KB), is now its own category at `categories/social-media-and-influencer-marketing.md`; the entries are unchanged and drop only the subcategory field, which would have repeated the page title. Marketing and Sales keeps its other eight subsections at 374,935 bytes. The largest page is now Finance and Trading at 378,666 bytes. Listed and held counts are unchanged.

**Code of conduct.** Reports now go to a dedicated forwarding address instead of the maintainer's personal email.

## 2026-10-30 — sixth feed-era sweep (6,368 → 8,046 listed; held 51 → 57)

**The 10/23 feed-diff run failed instead of filing a report.** The directory feed grew while `feed_diff.py` was paging through it (7,097 servers returned against a reported `total` of 7,087), and the count check added on 10/19 failed loud as designed, so no issue was filed that week. `load_feed()` now refetches the whole feed once when the paged count disagrees with `total` and still fails if the second fetch disagrees; offline files still fail on the first mismatch. This sweep was built against the full feed captured at sweep time: **8,292 servers** (anthropic 10, community 7,251, partner 1,031) and a **1,045-slug** web sitemap.

Count derivation:

- 6,368 listed + 51 held at sweep open
- + 2 contributor PRs, landed with the contributor as commit author: Hanging Context (#38), TraderWAI Charts (#40) = 6,370. A third, #41, re-pointed alexandria. to alexandria.place (no count change)
- − 1 two-surface removal: Ryanair (absent from all 8,292 feed servers and the sitemap; its slug page `/marketplace/connectors/ryanair` returns 404) = 6,369
- + 1,675 adds from 1,683 candidates: 1,717 feed entries match nothing on the list, − 18 that match held rows, − 14 in the known non-add set, − 2 known same-vendor siblings that share a listed entry's URL (Jotform App Builder, D&B Digital Audiences); 8 of the 1,683 → Held
- + 2 graduated from Held: DealFinder (now at gocottontail.com) and The 07:00 Brief (now at 0700.io), each with its own page
- = **8,046 listed + 57 held**

**Vendor URLs.** Every candidate URL was fetched and checked under the strict rule (the page's title, site name or heading must carry a distinctive part of the *product's* own name). 1,426 matched on the feed's declared URL. 182 more were confirmed on the product's own page, found from the feed's documentation link or MCP host. The last 75 (bot walls, sites unreachable from the sweep machine, developer or agency homepages) went through a second fetch channel: 60 kept, 14 re-pointed, 1 held. Candidates sharing a vendor URL with each other or with a listed entry (30) were checked for a page of their own: 16 re-pointed to one, 7 kept, 7 held. Eleven were resolved by hand after reading the pages. A post-merge audit of the new links found none to an MCP directory or a social profile; the two on a big-platform domain are the vendor's own product page (Claude Academy on Anthropic's academy.claude.com, LinkedIn Hiring Pro on LinkedIn's business site). Two repository links were moved to the products' own sites (Bugasura → bugasura.io, Panderr → panderr.com).

**Security screen** over all 1,683 candidates, the five 10/8 checks; 52 flags, none held. 31 lookalike-domain hits were distinct real products. 14 brand names in a connector name were honest third-party integrations (Google, Telegram, Discord, LinkedIn, Shopify, X, QuickBooks and Xero, YouTube, Amazon Seller Central, and three connectors naming Claude itself). Four government-styled hits are a bond Q&A library, a rent-data tool built on government statistics, a government-procurement search and a directory of government fax numbers, and none presents itself as a government. Three agent-directed phrases are ordinary tool-routing, feature or safety language (one tells the assistant never to send because an email asks it to).

**Entry text.** Written in eighteen batches from each connector's feed description and MCP tool names only, then checked by the validator. A full fidelity pass reviewed all 1,683 drafts against their source and changed 174. An adversarial check on a seeded sample of 60 reviewed entries then found 7 rule breaches (1 misleading, 6 minor), three of them one pattern: the catalog claims a write action that the connector's tool list does not include, and the entry repeated the catalog. All 7 were fixed; a mechanical scan of every entry for write verbs with no matching tool flagged 142, of which 3 were real and fixed (the rest were nouns, negations, or tools named in another language), and 3 more entries were narrowed where the catalog gates an action behind a setting or plan. In total 187 entries (11.1%) changed after drafting. Where a catalog claims an action and the tool list does not include it, the entry now follows the tools.

Held this sweep (8): Candour APP (the vendor homepage names neither connector and the app's documentation page returns 404) and Beauty & Wellness Biz Grader (no page names it), for which no page confirms the product; Enzo Notes, Spekboom Host, Form Backend, Klisten Cross Border, Klisten EntityResolver and Vivasites Marketing, which share a vendor URL with a listed sibling and have no page of their own.

Markers: 14 synced to the feed tier, all losing `C` on partner tier (AUTONOMAD, Sent, docsend.com, Aptus.AI - NextOS, CoinGecko, Jump, ClickFunnels, Cube Software, Sequence, Addgene, Optilogic, Promptless, Print.com, Backstory). Word and PowerPoint keep `A`.

Fixes beyond the adds: link check #39 — 235 of its 248 errors were TLS handshake failures on every page from productivity.md onward, a runner artifact (10 of 10 sampled sites were live); AIReady re-pointed to ai-ready.magicteams.ai (its GitHub repository returns 404). TryMermaid and CashSheet, carried from 10/19, both answer 200 and stay listed. Recall (500), Openpath (404), IndexLinks (503) and InflueXpert (timeout) were still failing on a direct fetch at sweep close; they stay listed and will be held if the next link check agrees. Hanging Context's entry from #38 got a fidelity fix against its catalog text. `name_url_check.py` gained one verified near-miss pair: LeadBot AI at leadbotapp.com (site title 'LeadBot AI — Chatbot that books appointments').

Page size: the Marketing and Sales page is now 477,644 bytes against the generator's 500,000-byte cap, about 56 entries of headroom; it needs splitting before the next sweep adds to it.

Not applied, for review: 599 vendor-URL drift items, 279 non-exact name matches, 68 sitemap slugs matching no list name, 33 web-only entries, 30 marker rows. The post-sweep diff's candidate adds are the known non-adds plus Very Simple Notes, Very Simple Projects, Jotform App Builder and D&B Digital Audiences; its removal candidates are PageHub, Bansaj and Streamline, as before. Snap Stack: [The back-room gig night](stacks/2026-10-30-back-room-gig-night.md).

One verified add landed in a follow-up commit: its catalog name begins with a clinical title and tripped the maintainer's pre-commit PHI check until an exact-string exception was added for it. Two other entries were reworded to clear the same check.

## 2026-10-19 — fifth feed-era sweep (4,675 → 6,368 listed; held 43 → 51)

**The 10/9 and 10/16 feed-diff reports were truncated.** The directory feed passed the 5,000-row page limit around 10/9, and `feed_diff.py` read only the first page, so [#31](https://github.com/rdmgator12/awesome-claude-connectors/issues/31) and [#33](https://github.com/rdmgator12/awesome-claude-connectors/issues/33) undercounted (3,761 feed entries matched on 10/16 against 4,783 the week before). `load_feed()` now follows `next_cursor` and fails loud when the server count disagrees with the feed's `total`. This sweep was built against the full feed captured at sweep time: **6,562 servers** (anthropic 9 · partner 963 · community 5,590; 974 web-sitemap slugs).

Count derivation:

- 4,675 listed + 43 held at sweep open
- + 2 contributor PRs, landed with the contributor as commit author: qrlia (#34), Equibles (#35) = 4,677
- − 1 held in the link-check fixes for #32/#36: Autonoma (every page on its domain returns 404, in link checks a week apart) = 4,676 listed + 44 held
- + 1,692 adds from 1,705 feed entries not on the list (after the known non-add set, 13 names that match held rows, and Jotform App Builder and D&B Digital Audiences, which share a listed entry's URL): − 2 known variants (Very Simple Notes and Very Simple Projects, the earlier names of Pinpal Notes and Pinpal Projects) − 4 regional or edition variants folded into one entry (V7 Go EU/US → V7 Go; Xakia United States/United Kingdom/Australia → Xakia; PRINTOOLS docs into PRINTOOLS) − 7 → Held
- = **6,368 listed + 51 held**

**Vendor URLs.** Every candidate URL was fetched and checked under the strict rule from the 10/8 correction pass: the page's title, site name or heading must carry a distinctive part of the *product's* own name, never only the vendor's. 1,423 matched on the feed's declared URL. 210 more were confirmed on the product's own page, found from the feed's documentation link or MCP host (129 of them at the product's own root). The last 72 (bot walls, sites unreachable from the sweep machine, developer or agency homepages, catalog names that differ from the site's brand) went through a second fetch channel: 52 kept their declared URL, 17 were re-pointed to the product's page, 2 were held and 1 folded as a variant. Four redirects were followed to the product's current domain: Chiostro Legal Ai, Vacamp, Sigil Brand Agency, and Code actu (now Meilleur Code Parrainage, which lists "Codeactu" as an alternate name). A review of 63 matches that rested only on dictionary words moved Fred Goals off a developer's personal site to its product site. Sixteen same-vendor groups (57 connectors) shared one URL: 36 were given their own verified product pages, 3 folded as variants, 2 held, and one connector per group keeps the shared URL.

**Security screen** over all 1,705 candidates and both PRs, the five 10/8 checks; 36 flags, none held. Brand names in a connector name were honest third-party integrations (WhatsApp Business, Facebook and Google Ads, a Medicare fee-schedule lookup, a CMS "for Claude"). Lookalike domains were all distinct real products. One Atlassian Forge app runs on Atlassian's own MCP hosting. Seven government-styled hits are procurement, disclosure or council-records data tools, and none presents itself as a government. The one agent-directed phrase ("paste the system prompt") refers to the user's own voice agent.

**Entry text.** Written in twenty batches from each connector's feed description and MCP tool names only, checked by a validator proven first against planted defects. Mid-sweep the validator was found to reject the country abbreviation "US" as a pronoun, which led some writers to blur or drop geography; it was fixed, and the fidelity pass put the source's place names back. A full fidelity pass then reviewed all 1,698 drafts against their source and changed 234 (13.8%). Most changes restored geography, made the description state a capability its use case relied on, or narrowed write verbs to the tools that exist ("deletes" became "trashes" where the catalog says deletion goes to the trash). Where a server's tool list held only meta tools (whoami, version, a generic call or query), which some servers expose before sign-in, the entry was rewritten from the catalog text. A final adversarial read of a seeded sample (60 entries, three per batch) found 6 breaches and no invented capability, number, place or platform: 1 borderline misleading (MailVakt's "inbox tests" now reads "email-receipt tests (not inbox-versus-spam placement)"), 3 use cases relying on a capability the description didn't name, and 2 wording nits. All six are fixed. Projected from the sample, roughly 5% of new entries may still have a use case that shows a capability the description leaves unnamed; those under-describe rather than over-claim and were not chased entry by entry.

Held this sweep (8): Autonoma; Global Travel Planner, DealFinder, Then & There (그때그곳) — Business Cards & Meeting Log, and EnergyInCloud, for which no page confirms the product; The 07:00 Brief, Lexplorer Workbench and Torgix Equipment Tools, which share a vendor URL with a listed sibling and have no page of their own. The 13 held rows whose names are in the feed were rechecked and none graduates: shared vendor URLs are still shared, Dango still returns Cloudflare 530, Aster Share 402, CSME has no DNS record, and the GTACityRP site still presents itself as a state government.

Markers: 9 synced to the feed tier, all losing `C` on partner tier (Yelp, Evernote, komoot, Blaze SQL, Rippit, Shop, Richpanel AI, WeTransfer, AfterShip Post-Purchase; every matched feed record agrees). Left as they are: 23 entries whose matched records sit at two tiers. PDF Viewer, Word and PowerPoint keep `A`.

Fixes beyond the adds: link checks #32 and #36 — Spendify re-pointed to spendify.money (the vendor moved domains; the feed agrees), Autonoma held, and saturation.io and www.vinilogy.com added to `.lycheeignore` (HTTP/2 negotiation failures from the runner, both sites live). CashSheet (Cloudflare 530) and TryMermaid (502) were still failing at sweep close after a single link-check report; they stay listed and will be held if the next check agrees. The other #32/#36 hits were transient. `name_url_check.py` gained six verified near-miss pairs, each confirmed by reading the site: Glo Invoie is the catalog's misspelling of Glo Invoice, and SecureSMTP, Clerq MCP, Dýrabær, LinkDrop and StrategyX are the vendors' own domains.

Not applied, for review: 467 vendor-URL drift items (grown by this sweep's re-points), 223 non-exact name matches, 56 sitemap slugs matching no list name, 32 web-only entries, 26 marker rows. The post-sweep diff's candidate adds are the known non-adds plus Very Simple Notes, Very Simple Projects, Jotform App Builder and D&B Digital Audiences; its removal candidates are PageHub, Bansaj and Streamline, as before. Snap Stack: [The kitchen-table bills night](stacks/2026-10-19-kitchen-table-bills-night.md).

One verified add landed in a follow-up commit: its catalog name is name-shaped beside an SSN label and tripped the maintainer's pre-commit PHI check until an exact-string exception was added for it.

## 2026-10-08 (later) — vendor-URL correction pass (4,678 → 4,675 listed; held 42 → 43)

An audit of the sweep's new links found no link to an Anthropic, Claude or MCP-directory page and none to a social profile, but it did find that the sweep's content check had accepted a page naming the *vendor* as a match for the *product*. About ninety new entries pointed at the developer's personal site, a development agency, or a parent company's homepage rather than the product. Rechecked with a stricter rule (the page title, site name or heading must carry a distinctive part of the product's own name), using the feed's documentation link and MCP host as the source for product pages:

- 92 vendor URLs re-pointed to the product's own verified page (for example My Flohmarkt from a consultancy's homepage to my-flohmarkt.de, Knighn from a developer's personal site to knighn.com, Carillon from a fractional-CTO site to carillon.dev, The Economist - Graphs and IDC Quanta from the publisher's homepage to the connector's page). Four followed redirects to the product's current domain: LinkyCal (now GoodInbound, "formerly LinkyCal"), OpenAlex (from its parent nonprofit), IANS and TecPass Communities.
- 1 held: Prativedan (the only working page is the developer's personal site; the product's own pages return 404).
- 2 folded as variants: Very Simple Notes and Very Simple Projects are the same vendor's earlier names for Pinpal Notes and Pinpal Projects (their domains now redirect there); they join the known non-add set (15).
- About thirty weak matches were kept on their URL after review because the URL already is the product's own site: the name appears only in another script (Korean, Japanese, Arabic, Hebrew), the title is a tagline (Icons8, AI2SQL, Namecheap), or a bot wall answers the sweep machine while a second channel confirmed the page.

The feed-diff's vendor-URL drift section grows by these re-points; that is expected, since the feed's author URL is the developer's page in each case.

## 2026-10-08 — fourth feed-era sweep, from feed-diff #27 (3,044 → 4,678 listed; held 26 → 42)

The largest sweep in the list's history. Worked from the Friday feed-diff report ([#27](https://github.com/rdmgator12/awesome-claude-connectors/issues/27), filed at 799 candidates) and rebuilt against the live directory feed captured at sweep time: **4,830 servers** (anthropic 9 · partner 909 · community 3,912; 922 web-sitemap slugs). The feed grew by 1,677 servers in the thirteen days since the 9/25 sweep, 855 of the candidates carrying an October `added_at`.

Count derivation:

- 3,044 listed + 26 held at sweep open
- + 4 contributor PRs, landed with the contributor as commit author: PostWire (#25), PlayDrop (#26), Aitho (#28), Shipvela (#30) = 3,048
- − 1 re-held in the link-check fixes for #24/#29: Dango (Cloudflare 530 since 9/28) = 3,047 listed + 27 held
- + 1,633 adds from 1,660 feed entries not on the list: − 11 known non-adds (five Windsor.ai variants, Bigin by Zoho CRM, Jotform Apps, PDF Tools, Streamline Icons, Illustrations, Emojis, Paytm Payment Gateway, PopHIVE Public Health Data) − 1 variant (Colaunched (public), folded into Colaunched) − 15 → Held
- − 2 delisted under the two-surface rule: Arkon Vault and Links Connect (absent from the feed under any name or domain and from the sitemap; their marketplace slugs 404). Links Connect is a repeat: delisted 9/24, back in the feed 9/25, gone again by 10/8.
- = **4,678 listed + 42 held**

**Vendor URLs.** Every vendor URL was fetched and its page title, site name or description checked for the product's or the vendor's name (too loose, see the correction pass above: a vendor-name match let developer, agency and parent-company homepages through): 1,529 matched on content from the sweep machine, and 84 more (bot walls, sites unreachable from the sweep machine's network, or pages where only the domain carried the name) were content-checked through a second fetch channel. Twenty-two feed URLs pointed at a developer's site (two of them dead), an agency, a parent company or a LinkedIn, Instagram, YouTube or GitHub profile rather than the product and were replaced with the product's own page (The Founding Reader, DebtStack, AALY, Nabled, Finito, Trains.fyi, Pakistan Case Law, Concertje, mcp.creatoros.ca, Internet Tools, Thavorn.asia, Yemen-Jobs, Gradient Builder, A-Char, Front-End Checklist, LivePage, CampVantage, Arihaan Jobs, Notiero, CV_builder, MCP & Skills Finder, SkedCast). Four malformed feed URLs (a scheme or host pasted twice, a missing dot) were repaired (mcp.holicay.com, Invent, PageHub, Yungle), and eight http-only URLs moved to https. Forty-eight same-vendor connectors that share one feed URL were given their own verified product pages (Good Turn Studio's fifteen apps, Lukka's five data products, Pinpal's three apps, among others); where no product page exists, one connector keeps the shared URL and the rest are held. Yuna is kept on its declared URL, UNVERIFIED: the domain is live but a bot wall answered both fetch channels.

**Entry text.** Written in twenty batches from each connector's feed description and MCP tool names only, then checked three ways: a mechanical lint (categories and subcategories, voice, punctuation, leading product name; proven against six planted defects), an adversarial read of a seeded random sample (60 entries, three per batch: no invented numbers, platforms or integrations, but ten breaches of the letter of the rules, three of them misleading), and, because one overstated description in 60 projects to dozens across the sweep, a full fidelity pass over all 1,633 entries against the feed text. That pass changed 256 entries (186 descriptions, 81 use cases), mostly use cases that implied a capability the description did not state, and verbs such as "updates" applied to more objects than the connector's write tools cover.

**Security screen.** New this sweep, run over all 1,660 candidates and the four PRs before any entry was written: brand names in a connector name (all eight hits were honest third-party integrations, such as "Checklist for Jira" and "Revenue Analytics for HubSpot"), lookalike domains within two edits of a major brand's (eighteen hits, all distinct real products), MCP endpoints on a big-brand domain the vendor does not own (four: three Atlassian Forge apps on Atlassian's own MCP hosting and one AWS API Gateway, all legitimate), government-styled sites on non-government domains (one real hit, held), and agent-directed text in the feed descriptions (four connectors carry ordinary tool-routing language, such as "use this whenever someone asks what is happening in crypto"; none overrides safety or impersonates anyone, they list normally, and no entry here repeats the instruction). The four PR diffs were checked for hidden characters, extra links and non-data files: none.

Held this sweep (15): Code de loi - GTACityRP (its site presents itself as the government of the State of Tennessee on a non-government domain; held under the impersonation screen), Academic report builder (404), FocusPulse (no content to either fetch channel), Task Ninja (the feed URL is an unrelated retailer and the product domain serves no readable content), Windowbox (http-only, no address record), and ten same-vendor connectors that share a URL with a listed sibling and have no page of their own (four ResumeNext tools, Domain & Redirect Checker, Events for Organisers, Table12 Manager, Roraima holiday rentals, ConstruChain Tracker, Rush SR Lap Analyzer). Still held: Aster Share (HTTP 402), CSME Developer Build Compliance and Content Filter (no DNS record), pensieve-notes and Virtualna Pisarna - By REWORQ (unchanged URLs).

Fixes beyond the adds: Superscout Platform moved off a subdomain that no longer resolves to its live product page; FRED added to `.lycheeignore` (HTTP/2 negotiation failure from the runner, site live). Two catalog names are malformed in the feed and are listed under the product's own name: `https://pagehub.dev/api/mcp` as PageHub and `app.bansaj.pitam.com.npBansaj` as Bansaj. Both will show as candidate adds and removal candidates in every feed diff until the feed is corrected; they join the known non-add set. Sgewise keeps the catalog's spelling (the vendor is Segwise) and is recorded in `name_url_check.py` with Better Angles and C8 FX Hedge, whose domains legitimately differ from their names. Aitho's and Shipvela's contributed descriptions were moved into the list's third-person voice.

Markers: 26 synced to the feed tier, all losing `C` on partner tier (Chariot, Upwork, Constant Contact and 23 more; exact-name matches whose every matched feed record agrees). Left as they are: Airwallex, Lindo AI, Clarity AI, Consensus, Aurora and Trellis (matched feed records at two tiers), and the Anthropic-built PDF Viewer, Word and PowerPoint keep `A`.

Not applied, for review: 243 vendor-URL drift items, 181 non-exact name matches, 49 sitemap slugs matching no list name, 32 web-only entries, 24 marker rows (split-tier records, loose or domain matches, and the three Anthropic-built entries). The post-sweep diff's candidate adds are the 11 known non-adds plus PageHub and Bansaj; its removal candidates are Streamline (the known rename), PageHub and Bansaj. Snap Stack: [The medical-bill and appeal night](stacks/2026-10-08-medical-bill-and-appeal-night.md).

Also on 10/8: link checks #24 and #29 closed (FRED ignored, Dango re-held, Superscout re-pointed; tooluniverse.org and voris.ai were transient).

## 2026-09-25 — third feed-era sweep, from feed-diff #21 (2,980 → 3,044 listed; held 29 → 26)

Worked from the Friday feed-diff report ([#21](https://github.com/rdmgator12/awesome-claude-connectors/issues/21)) and rebuilt against the live directory feed at sweep time: **3,153 servers** (anthropic 9 · partner 831 · community 2,313). The report was filed at 3,140; 11 more candidates landed before the sweep ran.

Count derivation:

- 2,980 listed at sweep open (after the 9/25 link fixes)
- + 58 adds from 72 feed entries not on the list: − 11 known non-adds (five Windsor.ai variants, Bigin by Zoho CRM and Jotform Apps share a listed entry's URL; PDF Tools, Streamline Icons, Illustrations, Emojis and PopHIVE Public Health Data are naming drift of listed entries; Paytm Payment Gateway, as before) − 3 → Held
- + 6 graduated from Held on verified product pages: 1Stay, Community Pulse, Dango, Denodo MCP Connector, droplinked, Pasteapp
- = **3,044 listed + 26 held** (held: 29 − 6 graduated + 3 new)

Links Connect is back: delisted on 9/24 under the two-surface rule, it has reappeared in the feed and returns with its 9/24 text. Six feed vendor URLs pointed at a developer, a parent company or an agency rather than the product, and were replaced with the product's own page after a content check (Iminify, HELEN by ELIKA, comethru, Pics.io, FALCON Verify, EDINET DB). Every vendor URL was content-checked through a second fetch channel, not the sweep machine's network.

Held this sweep: Virtualna Pisarna - By REWORQ (the feed URL is the agency's homepage and no product page exists), pensieve-notes (the feed URL is the developer's personal site), Capi Agent (shares its URL with Capi Agent for Merchants, whose product that page is). Still held: Aster Share (HTTP 402 on every page) and CSME Developer Build Compliance and Content Filter (its domain has no DNS record).

Markers: 3 synced to the feed tier (Expensify, Spara and Ubersuggest lose `C` on partner tier). The other marker rows in the report either already agree on an exact-name match or have a name the feed carries at two tiers; PDF Viewer, Word and PowerPoint keep `A`.

Not applied, for review: 190 vendor-URL drift items, 139 non-exact name matches, 45 sitemap slugs matching no list name, 31 web-only entries. The one removal candidate, Streamline: Icons, Illustrations and Elements, is the listed name of the product the feed calls Streamline Icons, Illustrations, Emojis, so it is not a removal.

Also on 9/25: link checks #20 and #22 closed with no link rot (elixion.ai and valossa.com ignored as bot-armored; lychee timeout 20 s → 30 s).

## 2026-09-24 — per-category pages, and the second feed-era sweep (2,562 → 2,982 listed; held 39 → 27)

**The README went dark past 512 KB.** The 9/14 sweep took the single-file README to 764,327 bytes; GitHub stops rendering a markdown file at about 512 KB, so the page cut off mid-entry inside Marketing and Sales and roughly 800 entries — Observability through Travel, plus the Held table and Related — were invisible on GitHub for ten days. Entries now live on one generated page per category under `categories/`; the README is the front page and category index. The generator fails any page over 500,000 bytes, and a new CI step runs awesome-lint's entry rules over every category page.

**The web directory moved.** claude.com now serves connector pages at `/marketplace/connectors/<slug>` (old `/connectors/` paths redirect). `feed_diff.py` matched zero sitemap slugs and would have reported 34 removal candidates, 32 of them web-only entries; it now accepts both paths (835 slugs) and fails loud on zero.

Feed on the day: **3,088 servers** (anthropic 9 · partner 824 · community 2,255).

Count derivation:

- 2,562 listed at sweep open
- + 421 adds from 444 feed entries not on the list: − 7 sharing a listed entry's URL (five Windsor.ai variants, Jotform Apps, Bigin by Zoho CRM) − 7 variants (Orgvue US/AP/EU and Clara Mexico/Colombia/Brazil each merged into one entry; PopHIVE Public Health Data, PDF Tools and Streamline Icons, Illustrations, Emojis are naming drift of listed entries) − 2 not added (Paytm Payment Gateway, per the 9/14 ruling; Minutes Conversation Memory, handled as a rename) − 7 → Held
- − 1 delisted under the two-surface rule: Links Connect (absent from the feed under any name or domain, from the sitemap, and its marketplace slug 404s)
- = **2,982 listed + 27 held** (held: 39 − 13 graduated − 2 folded into listed entries + 3 new; 4 re-held with a fresh reason)

Also this sweep: "Minutes — Meeting Memory for AI" renamed to the catalog's "Minutes Conversation Memory" and moved from minutes.me (a parked domain) to its product site. Five feed vendor URLs pointed at a developer portfolio, a parent company, an agency or an unrelated firm rather than the product (TryMermaid, Deley, Embarko, Screens.icu, Mappenings) and were replaced with the product's own verified domain; twelve profile, LinkedIn or image-asset feed URLs were resolved through the feed's documentation link. 10 provenance markers synced to the feed tier (exact-name matches only); Consensus, Clarity AI and Trellis were left as they are because each matches two feed records with different tiers, and the Anthropic-built PDF Viewer, Word and PowerPoint keep `A` though the feed lists them as partner tier. Not applied, for review next sweep (feed diff re-run after the merge): 191 vendor-URL drift items, 136 non-exact name matches, 40 sitemap-only slugs, 5 `C` markers suggested by loose matches. The re-run's candidate adds are exactly the 11 known non-adds above, and its one removal candidate is the Streamline rename. Snap Stack: [The small-firm litigator's Monday](stacks/2026-09-24-small-firm-litigator.md).

## 2026-09-14 — first feed-era sweep (1,629 → 2,562 listed; held 71 → 39)

The first sweep applied from the Friday feed-diff report ([#16](https://github.com/rdmgator12/awesome-claude-connectors/issues/16)), rebuilt against the live directory feed on the day: **2,645 servers** (anthropic 9 · partner 794 · community 1,842). The web sitemap doubled between 9/7 and 9/11 (405 → 806 slugs), all partner/anthropic tier — still no community entries on the web surface.

Count derivation:

- 1,629 listed at sweep open (1,627 on 9/7 + GoodBarber #15 + Brixa Studio #14, both merged 9/14)
- + 941 adds from 985 feed candidates: − 2 already listed by exact name (ラッコキーワード, 다나와 가격비교), − 4 naming-drift variants of listed entries (Streamline, PDF Tools, Paytm Payment Gateway, Milan Metro Status), − 6 sharing a listed entry's URL (Jotform Apps, four Windsor.ai variants), − 32 → Held
- − 8 delisted under the two-surface rule: Asteroid, Biomni Lab, Clockwise, DoorDash, GitHub MCP, GitLab, OpenArt Lite, Qlik (absent from the feed under any name or domain, from the sitemap, and their `claude.com/connectors/<slug>` pages 404 or redirect)
- = **2,562 listed + 39 held** (held: 71 − 62 graduated on their feed URLs + 30 new rows; 2 rows re-held with a fresh reason)

Held reasons this sweep: 14 feed URLs that are a profile/org or asset page rather than a product page, 15 entries sharing a vendor URL with another new entry (lint rejects duplicate links), 2 dead vendor URLs (Dango, NeetoRecord), 1 with no vendor URL (Pasteapp). 15 entries kept on their declared URL though unreachable from the sweep machine (noted UNVERIFIED in the sweep report).

Also this sweep: 250 provenance markers synced to the feed's verified tier (exact-name matches only: 202 gained `C`, 40 lost it on partner tier, 8 gained `A`); `feed_diff.py` tokenizer fix so names with no ASCII letters match themselves; 356 adds in the three subcategorized sections carry subcategories. Not applied, for review next sweep: 175 vendor-URL drift items, 94 non-exact name matches, 38 sitemap-only slugs. Snap Stack: [The one-person supply chain](stacks/2026-09-14-one-person-supply-chain.md).

## 2026-08-10 — catalog-doubling catch-up sweep (841 → 1,625 listed; held 19 → 72)

The largest sweep in the list's history. The in-app catalog measured **1,691 unique entries** — the first untruncated export (snapshot: [docs/catalog-snapshots/in-app-2026-08-10](catalog-snapshots/in-app-2026-08-10/)) — while the curated web directory sat unchanged at 405 slugs. Likely accelerant: the [MCP 2026-07-28 spec revision](https://modelcontextprotocol.io/specification/2026-07-28/changelog) moved the protocol to a stateless request/response core, letting a connector run as a serverless request handler. Of the 847 catalog additions, **281 carry the catalog's `New` badge**; the remainder were live earlier but invisible below the 2026-07-23 export's truncation point.

Count derivation:

- 841 listed (2026-07-23)
- − 3 delisted under the two-surface rule: Klarity, macOS, Mnemoverse Memory (the latter two carried as candidates since 7/23)
- + 790 verified additions (847 unique catalog additions − 53 unverifiable → Held − 4 same-product variant pairs merged: Fospha regions, Badger Maps tiers, CE Cosmos products, Articulate EU)
- − 1 pre-existing variant folded (Massive Market Data desktop extension → Massive)
- = 1,627 at sweep close
- Post-sweep QA: DNS Inspector demoted to Held (vendor match inferred, page fetch 400); Harness MCP Server folded into Harness (variant rule); dot. graduated from Held (vendor page confirmed) — its Held row removed
- = **1,625 listed + 72 held** (held: 19 + 53 + 1 − 1)

Also this sweep: eight catalog renames tracked (Harness.io → Harness, Jus Mundi → Jus AI by Jus Mundi (Light Mode), Channel3 MCP → Channel3 Shopping, LogRocket MCP → LogRocket, Nuvemshop-mcp → Nuvemshop, GuruWalk → GuruWalk – Tours & Activities, Agentic Presentations by SlidesGPT → SlidesGPT, Perseus Vault suffix drop). Every added URL search-verified, then liveness-checked (756× HTTP 200; bot-walled domains confirmed alive via DNS-over-HTTPS). PR #4 (PodPast) closed under the two-surface gate. Connector of the Week retired in favor of the Connector Snap Stack ([docs/stacks](stacks/)).

## 2026-07-30

- dot. added to Held for Verification (7/2 in-app sighting; getdot.ai ruled out). Graduated 2026-08-10 after leaveadot.com confirmed.

## 2026-07-23 — +106 (735 → 841 listed)

Official tier moved in volume (ElevenLabs, v0, Railway, AngelList) alongside ~100 Community additions. BlueConic re-added after its 7/15 removal — the two-surface rule cuts both ways. Seven in-app renames tracked (Mozilla MDN → MDN, CData → CData Connect AI, Tableau MCP Server → Tableau, among others). Held for Verification section created — 18 entries published transparently rather than shipped with guessed links. COTW: Anthropic Economic Index.

## 2026-07-15

First-ever removals under the newly codified two-surface rule: Outlook (folded into Microsoft 365), BlueConic, protocols.io. Two-surface methodology written into CONTRIBUTING.
