# Release candidate audit — v0.13.0-rc.1

This candidate is an early independent CAQDAS implementation, not a certified substitute for established packages. No formal release tag, product announcement or empirical usability claims are implied.

## Reproducible checks
- `npm run check`, `npm test`: synthetic model regression, published exercise count reconciliation, known kappa fixtures (including -1, zero, 1 and undefined), encryption failure/roundtrip, code/project isolation, quote provenance, revision invalidation.
- `python tests/test_local_server.py`: synthetic native documents/reports, explicit extraction limits, simulated service responses and consent, loopback protections.
- `python scripts/build_single.py`; verify no diff on rebuild. `python scripts/package_release.py`: deterministic explicit public allowlist. Inspect SHA256SUMS.
- `python -m playwright install chromium`; `python tests/smoke.py`: Chromium UI flow including both languages, sample, isolated projects, coding, reports, encrypted backups and no external browser requests. CI reports actual results per commit. Other browsers/OSs and authenticated third-party service availability require separate testing.

## Scientific interpretation
- Cohen's kappa is binary per code, for units jointly and explicitly reviewed on the current revision. Default interface scope is original units; all units is a deliberate opt-in. The 2×2 counts, observed proportion, eligible and reviewed counts and unit ledger are exportable. No arbitrary threshold, p-value, confidence interval or full-study validity is inferred. Incomplete review is a subset, not a representative sample. Freeze segmentation and definitions before independently exchanging coding. Overlapping spans are not independent units; no boundary-agreement coefficient is provided.
- Coding findings and excerpts share report identifiers. Provenance CSV records source, root, exact zero-based end-exclusive UTF-16 range and stable IDs, including the report identifier. Counts concern coding units, not statistical independence or causal relationships. Code cooccurrence means shared unit, not spatial proximity. Lexical counts are not stemming or semantic analysis.
- Source citation styles are draft templates, not verified CSL standard implementations. Check the target journal. The authorized article exercise is a reconstruction of supplied published tables, not a new independent coding or evaluation. Two inferred identifier repairs are transparent and pending external verification; no invented title for the unmatched date.
- PDF extraction is not native page-region annotation or OCR. Blank/textless pages require explicit intervention. XLSX and DOCX extract limited text structures. Check source text manually; no silent size truncation. No media coding or simultaneous collaboration.

## Privacy and release gate
- Only source, public authorized sample, documentation, tests with synthetic data, and public assets in the package. MIT covers software, not third-party source texts. Never commit research archives, credentials, private manuscripts, or personal account data. Reviewer files contain source/metadata/codebook by design and require authorization before sharing, but omit private notes, previous coding, translations, summaries and non-schema extensions.
- Native encryption protects backups at rest with a strong passphrase; it does not protect an unlocked device or plaintext exports. No independent penetration/security audit, no recovery service. Optional providers require explicit configuration/consent, and availability/charges/data policies remain their own. Avoid them for confidential data.
- Real-world usability validation, independent peer-review of methodology, accessibility audit, browser/OS matrix and independent security audit remain open. No claims of complete equivalence, institutional approval or external adoption.
