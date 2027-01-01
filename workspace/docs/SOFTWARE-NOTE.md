# OpenThematic: a local-first qualitative analysis workspace for humanities research

**Software description — draft, version 0.5.0. Not a peer-reviewed paper.**

## Abstract
OpenThematic offers a browser-based workspace for organizing source metadata, segmenting textual material, manual qualitative coding, analytic memos, thematic hierarchies, evidence retrieval, and descriptive coding statistics. It targets researchers working with right-to-left Persian and Arabic texts as well as English. The application stores unlocked work in memory, provides authenticated encrypted backup files, and does not transmit research text to an external backend in standalone mode; optional cloud requests need explicit user authorization. The current development preview is intended for evaluation with a published-article teaching exercise or synthetic test examples. The v0.5 development suite includes 23 core tests and 12 local-companion tests, with synthetic fixtures and mocked providers. Check current CI for end-to-end status. Independent user studies, security auditing, and comparative evaluation remain future work.

## Statement of need
Researchers often combine source management, close textual reading, evidence notes, coding, and reporting across several applications. A small dependency-free workspace provides an alternative for teaching and exploratory manual coding, especially where right-to-left text and offline operation are important. OpenThematic does not claim to replace established qualitative-analysis systems or to automate interpretation.

## Method and implementation
Source text is segmented by non-empty lines. Each segment retains its document identity, reference and memo. Multiple codes can be attached per coder, and codes may be linked to three hierarchical levels of themes. Retrieval combines normalized text, reference, source, memo and code matching. For two explicitly reviewed coder assignments, the software calculates binary per-code Cohen's kappa; absent assignments are treated as negative. Degenerate marginals are reported as undefined rather than assigned an arbitrary value. Code co-occurrence counts segments containing both codes, not statistical correlation or causality.

The self-contained application is written in plain JavaScript with HTML/CSS and the Web Crypto API. Backups use AES-GCM with randomized salt and nonce and PBKDF2 key derivation. The local companion can generate native DOCX and XLSX reports and extract text from common document formats. Report exports are unencrypted. Optional scoped AI suggestions and machine translation are separated from human coding decisions. The documentation explains the limits of local storage and the need to organize independent coding using separate encrypted reviewer copies and to confirm revision-compatible merges; the main view is not a blinded simultaneous workspace.

## Availability and evaluation
- Source: https://github.com/SeyyedAliMarandi/OpenThematic
- Version: https://github.com/SeyyedAliMarandi/OpenThematic/releases/tag/v0.5.0
- Public demonstration (synthetic data recommended): https://seyyedalimarandi.github.io/OpenThematic/
- License: MIT
- Reproducible exercise: [QUICKSTART.md](QUICKSTART.md)
- Proposed evaluation: [VALIDATION.md](VALIDATION.md)

No private research data, participant recruitment, user-study results or usage claims are included. Before a journal submission, contributors should confirm credit, add verified literature references, complete the evaluation, and comply with the journal's authorship and AI disclosure requirements.
