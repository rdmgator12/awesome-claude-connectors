# Awesome List for Claude Connectors [![Awesome](https://awesome.re/badge.svg)](https://awesome.re) [![Last Commit](https://img.shields.io/github/last-commit/rdmgator12/awesome-claude-connectors)](https://github.com/rdmgator12/awesome-claude-connectors/commits/main)

<p align="center">
  <img src="media/banner.svg" alt="Awesome Claude Connectors" width="800">
</p>

> A comprehensive directory of the connectors in Anthropic's [Claude Connectors catalog](https://www.anthropic.com/partners/mcp) — 30,895 MCP integrations across both catalog surfaces (the curated web directory and the in-app catalog, which additionally surfaces community-built and desktop-extension connectors), plus 810 held pending vendor verification, organized by category with descriptions and use cases.

**Last updated:** January 1, 2027 | **Connectors tracked:** 30,895 listed + 810 held | **Categories:** 33

If this list saved you a search, [star it](https://github.com/rdmgator12/awesome-claude-connectors) so the next person can find it.

Claude connectors are MCP (Model Context Protocol) servers that extend Claude with real-time access to external tools, data sources, and services. They work across Claude.ai, Claude Desktop, Claude Mobile, Claude Code, and Claude Cowork. Connectors in the **curated web directory** are vetted by Anthropic for security, reliability, and compatibility; the **in-app catalog** additionally surfaces community-built and local desktop-extension connectors that Anthropic makes available but does not itself build or vet. This list tracks the union of both surfaces — see CONTRIBUTING.md for the two-surface methodology.

For more information, see the [Connectors Documentation](https://claude.com/docs/connectors/directory), [Submission Guidelines](https://claude.com/docs/connectors/building/submission), and [MCP Protocol Specification](https://modelcontextprotocol.io).

Connectors marked with **`A`** are built and maintained by Anthropic. Connectors marked with **`C`** carry the in-app catalog's Community badge — published in the catalog by Anthropic but built by third parties and not vetted the way web-directory entries are. `C` markers currently reflect the 2027-01-01 catalog capture, taken from the directory feed's verified tier (community → `C`, partner → none) and re-synced every sweep.

This list is maintained weekly. To contribute, see [CONTRIBUTING.md](CONTRIBUTING.md).

> This is an independent, community-maintained list. Not affiliated with, endorsed by, or sponsored by Anthropic PBC. "Claude" and related marks are the property of Anthropic PBC. Each connector is the property of its respective owner.

> [!TIP]
> ### Splice — January 1, 2027
>
> Each sweep features a Splice: a persona and a small set of connectors joined for one job. Past Splices are archived in [docs/stacks](docs/stacks/); sweep-by-sweep history lives in the [changelog](docs/CHANGELOG.md).
>
> **The first useful print** — Kiln 3D Printing *(new)* · ParaMat3D *(new)* · Part Dimensions & CAD (Xem Studio) · OwlCAD · running in **Claude**
>
> A family with a 3D printer at home and a part to make that has to fit something real, one conversation: ask Xem Studio for the sourced dimensions of the thing it must fit, such as a bolt pattern, a thread or a circuit board's mounting holes, and for a fit class; have OwlCAD build the part to those numbers, check it for overhangs and thin walls, see whether it fits the printer's bed, and export a 3MF; give ParaMat3D the filament's name or the spool's barcode for its print settings, and have it check the job against the printer and spool limits; then bring the file into Kiln, which runs on the computer next to the printer, slices with the slicer already installed there, starts the print once a person approves it, and watches it on camera, with pause and cancel in the same chat. Two new connectors that know the spool and run the printer, two proven ones that know the dimensions and draw the part, with Claude carrying the measurements and the file between them. Xem Studio's sizes are exact nominal millimetres with no tolerance added, ParaMat3D's settings are a starting point and not a guarantee, and OwlCAD needs a Pro account. The approval to print, the first layer and the hot nozzle stay with the adult at the machine. Composed, not yet field-tested — if you run it on a real print, send a Field Report (see CONTRIBUTING).

---

## Contents

- [Categories](#categories)
- [Held for Verification](#held-for-verification)
- [Related](#related)

---

## Categories

Each category has its own page; the list outgrew what GitHub will render as a single file. The largest categories are split again, into one page per subcategory.

| Category                                                                                     | Connectors |
| -------------------------------------------------------------------------------------------- | ---------- |
| [AI and ML](categories/ai-and-ml.md)                                                         | 486        |
| [Automation and Integration](categories/automation-and-integration.md)                       | 164        |
| [Calendar and Scheduling](categories/calendar-and-scheduling.md)                             | 231        |
| [Cloud and Infrastructure](categories/cloud-and-infrastructure.md)                           | 454        |
| [CMS and Web Building](categories/cms-and-web-building.md)                                   | 561        |
| [Communication](categories/communication.md)                                                 | 647        |
| [Customer Support](categories/customer-support.md)                                           | 368        |
| [Data and Analytics](categories/data-and-analytics.md)                                       | 2,017      |
| [Design and Creative](categories/design-and-creative.md)                                     | 1,306      |
| [Desktop Automation](categories/desktop-automation.md)                                       | 30         |
| [Development Tools](categories/development-tools.md)                                         | 1,000      |
| [Documents and Files](categories/documents-and-files.md)                                     | 506        |
| [Ecommerce and Marketplace Selling](categories/ecommerce-and-marketplace-selling.md)         | 747        |
| [Education](categories/education.md)                                                         | 796        |
| [Entertainment](categories/entertainment.md)                                                 | 539        |
| [Finance and Trading](categories/finance-and-trading.md)                                     | 2,726      |
| [Government and Nonprofit](categories/government-and-nonprofit.md)                           | 438        |
| [Healthcare and Life Sciences](categories/healthcare-and-life-sciences.md)                   | 544        |
| [Jobs](categories/jobs.md)                                                                   | 645        |
| [Legal](categories/legal.md)                                                                 | 1,136      |
| [Lifestyle and Local](categories/lifestyle-and-local.md)                                     | 3,712      |
| [Market Data and Investment Research](categories/market-data-and-investment-research.md)     | 626        |
| [Marketing and Sales](categories/marketing-and-sales.md)                                     | 2,544      |
| [Observability and Monitoring](categories/observability-and-monitoring.md)                   | 232        |
| [Productivity](categories/productivity.md)                                                   | 3,595      |
| [Project Management](categories/project-management.md)                                       | 585        |
| [Research and Academic](categories/research-and-academic.md)                                 | 340        |
| [SAP](categories/sap.md)                                                                     | 11         |
| [Security](categories/security.md)                                                           | 509        |
| [SEO and Web](categories/seo-and-web.md)                                                     | 804        |
| [Social Media and Influencer Marketing](categories/social-media-and-influencer-marketing.md) | 917        |
| [Ticketing and Events](categories/ticketing-and-events.md)                                   | 366        |
| [Travel](categories/travel.md)                                                               | 1,313      |

## Held for Verification

Every link on the category pages has been checked against the live page: a URL ships only when the page content confirms the product. Another 810 catalog entries are real but have no confirmed vendor page yet, so they are listed without a link, each with the reason, in [HELD.md](HELD.md). If you are the vendor, or know the product's own page, open an issue or PR with the URL.

## Related

- [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) - Model Context Protocol servers powering many of the connectors above.
- [awesome-llm-apps](https://github.com/Shubhamsaboo/awesome-llm-apps) - LLM-powered applications across providers.

---

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](https://creativecommons.org/publicdomain/zero/1.0/)

To the extent possible under law, [Ralph Martello](https://github.com/rdmgator12) has waived all copyright and related or neighboring rights to this work.
