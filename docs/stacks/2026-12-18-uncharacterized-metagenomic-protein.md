# Splice — Triage for an uncharacterized metagenomic protein

*2026-12-18 · ninth Splice*

**[mgdb: metagenomic database](https://conjectures.claude.com/methods/mgdb)** *(new)* · **[bioRxiv](https://www.biorxiv.org)** · **[PubMed](https://pubmed.ncbi.nlm.nih.gov)** · **[ChEMBL](https://www.ebi.ac.uk/chembl)** — running in **Claude**

A computational biology researcher investigating an uncharacterized protein sequence from a sequencing run, one conversation: start with mgdb to match the sequence to close relatives, inspect its Pfam domains and neighboring genes on the contig, check the public samples it came from, and run a Foldseek search when sequence relatives are too distant; take the resulting family or domain names to bioRxiv to check recent preprints posted before peer review and see whether any have since been published; search PubMed for peer-reviewed citations, abstracts, related articles, and full text where PubMed Central carries it; when the matches point to a characterized biological target, ask ChEMBL for known bioactive compounds, quantitative bioactivity data, mechanisms of action, and ADMET properties. One new Anthropic-built connector holding over 15 billion proteins from public archives, three proven ones holding the preprints, peer-reviewed literature, and bioactivity records, with Claude carrying identifiers between them. All four connectors are read-only; mgdb is in beta with hourly limits, and lab validation, experimental interpretation, and citation verification stay with the researcher.

*Status: composed, not yet field-tested against a real sequencing run. If you run it, send a Field Report (see CONTRIBUTING).*
