# Qualitative analysis benchmark (development preview 0.12)

Benchmarked capabilities against public product documentation, not a licensed hands-on comparison; no proprietary UI or assets copied.

| Workflow | OpenThematic 0.12 | Remaining gap to mature CAQDAS |
|---|---|---|
| Text coding | Source-linked exact UTF-16 spans, overlapping quotations, multiple codes, in-vivo coding | Visual highlighting across the whole continuous document; native PDF region coding |
| Retrieval | AND/OR/NOT within one coding unit, document/group/attribute filters, batch coding | Spatial overlap/proximity and sequence queries across separate units |
| Cases and variables | One group and named string attributes per document; group matrix | Independent cases, typed attributes, multiple sets, survey/focus-group workflows |
| Codebook | Definitions, three-level thematic network, CSV, merge | Arbitrary hierarchy, code splitting, portable REFI-QDA codebook/project interoperability |
| Summaries and memos | Source-linked paraphrases, summaries with stale-evidence detection, dated journal | Full interactive summary grid, project-wide memo links, immutable audit history |
| Lexical analysis | Unicode counts, user stop words, source/group filters | Lemmatization, concordance, collocation, dictionaries |
| Intercoder reliability | Exact revision-stamped two-coder Cohen kappa for mutually reviewed coding units | Independent span-boundary agreement, more than two coders, additional coefficients |
| Media | Text extraction from PDF/Word/Excel via optional local companion | OCR, audiovisual timelines, image regions, transcription and annotations |
| Collaboration | Encrypted local archives and independent reviewer copies | Concurrent multi-user editing, enterprise roles and server sync |
| AI and export | Optional user-configured local/remote integrations; existing CSV and companion office reports | No bundled paid AI subscription; no guarantee of external provider availability |

**Unit caveat:** quotation creation adds a new coding unit; count matrices and agreement use units, not character coverage. Overlapping separate quotes are not proximity/overlap co-occurrence. Plan shared units before independent coding. Word frequencies exclude derived quotations. Document groups/attributes, journal and summaries are part of the private project; journal is not an immutable audit log. Reviewer copies exclude journal, paraphrases and summaries.

Vendor documentation: [MAXQDA](https://www.maxqda.com/help/), [NVivo](https://lumivero.com/products/nvivo/), [ATLAS.ti](https://atlasti.com/), [QualCoder](https://github.com/ccbogel/QualCoder). Priorities: continuous-document highlighting, case model, REFI exchange, proximity analysis, media with privacy-preserving local extraction.
