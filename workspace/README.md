# OpenThematic

[Live workspace](https://seyyedalimarandi.github.io/OpenThematic/) · [Standalone edition](https://seyyedalimarandi.github.io/OpenThematic/OpenThematic.html) · [Browser checks](https://seyyedalimarandi.github.io/OpenThematic/tests/workflow.html)

## 2.3.0-rc.1 · Guided thematic analysis

Design → Method → Sources → Analysis → Review → Writing → Export. Design and method drafts are shared with the manuscript. Use the stage selector on mobile and the project strip on desktop. Save an encrypted file before closing.

طراحی، روش، منابع پژوهش، تحلیل، بازبینی، نگارش و خروجی در یک مسیر قرار دارند. پاسخ‌های طراحی و روش در مقاله هم نمایش داده می‌شوند. برای نگهداری پروژه پیش از خروج پشتیبان رمزدار بگیرید.

Follow the guided actions on the start page. Coverage counts original passages with a code applied directly or to a quotation. Joint review counts only current review marks for both coders. Neither is a reliability score.

Under **Theme network**, search by passage, reference, source, code or theme. Filter by coder or incomplete path and download matching assignments as CSV.

Under **Export**, export text and multi-coder assignments as QDPX. Full source text is included. Memos are opt-in. The codebook is flat. Use evidence CSV for hierarchy and an encrypted backup for the full workspace. Interchange is export-only. Tested for XML parsing, Unicode offsets, repeated spans and reference integrity. External application compatibility still needs independent validation.

در «شبکه مضامین» مسیر هر عبارت تا مضمون فراگیر را جست‌وجو کنید. در «گزارش و خروجی» فایل QDPX شامل متن کامل و کدگذاری هر دو نفر است. یادداشت‌ها اختیاری‌اند. برای حفظ ساختار مضامین، خروجی شواهد و برای ادامه کار، پشتیبان رمزگذاری‌شده بگیرید.

[Launch the workspace](https://seyyedalimarandi.github.io/OpenThematic/) · [فارسی](README.fa.md)

Build the standalone file with `python3 scripts/build_single.py` from this directory.

Local-first guided academic manuscript and qualitative coding workspace for Persian, Arabic, and English research texts. **Development preview (v2.3.0-rc.1).** It is an independent open-source tool, not affiliated with OpenAI or any proprietary qualitative-analysis product.

The v0.9 interface includes original local vector icons, accessible navigation, a visual research workflow, responsive cards, and light/dark styling.

A six-step guided workflow and context-specific document import are now available. For optional Google account / Drive connection on the local companion, see [Google Drive setup](docs/GOOGLE-DRIVE.md). Static web hosting does not provide independent user accounts.

## Multiple independent research projects
Use **New project** to create another research study without replacing the open one. The project selector switches the active project, so sources, codebooks, assignments, themes, reviews, memos, translations, reports and settings never mix. Save the active project as an encrypted `.otx` file or **Save all projects** as a single encrypted `.otw` workspace. Opening an archive in a nonempty workspace appends independent copies without replacing existing projects; the archive's active project is selected. Projects remain in browser memory until a backup is saved. The workspace holds at most 100 projects; archives over 100 MB should be saved individually. Persian/Arabic comma and English comma both separate family and given names for citation generation.

## Quick start
Requires a modern browser. Download the source, then serve only the project directory locally:
```sh
python3 -m http.server 8765 --bind 127.0.0.1
```
Open http://127.0.0.1:8765 in the browser. No internet access or account is required. Do not serve private research files from the same directory. Browsers may restrict Web Crypto on some file:// origins; localhost is recommended.

[Try the public demo](https://seyyedalimarandi.github.io/OpenThematic/) (published article exercise) · [Standalone HTML](https://seyyedalimarandi.github.io/OpenThematic/OpenThematic.html) · [فارسی](README.fa.md) · [Quick start](docs/QUICKSTART.md) · [Changes](CHANGELOG.md) · [Feedback](https://github.com/SeyyedAliMarandi/OpenThematic/issues)

## Workspace (v0.6)
Grouped navigation, a locally embedded OFL Arabic/Persian UI font, responsive layout, visible saved state and an editable published-article exercise and a clickable code-by-source/page matrix. See [font license](assets/FONT-LICENSE.txt).

## Independent coding and native reports (v0.5)
Export an encrypted blank reviewer copy and merge the reviewer’s completed assignments into a selected coder slot after exact revision checking and explicit conflict confirmation. The local companion now produces native Word and Excel evidence reports. See [reviewer workflow](docs/REVIEWER.md) and [local setup](docs/INSTALL.md).

## Research studio (v0.4)
Citation templates, machine translation via optional Google Cloud API, local charts with optional AI layout recommendations, OpenAI image generation, and project preferences. See [integration details and limitations](docs/INTEGRATIONS.md).

## Integrations (v0.3)
Import text, CSV, RIS and CSL JSON directly in the browser. The optional loopback companion extracts text-layer PDF, DOCX and XLSX, searches Crossref/DataCite, and connects to local Ollama or explicitly enabled OpenAI API. See [setup and privacy instructions](docs/INTEGRATIONS.md).

## Features
- Source bibliography, citation metadata, UTF-8 text file import, searchable evidence cards (including memos and code filters), and descriptive code analytics.
- Persian-first interface (RTL), English toggle and Arabic/Persian normalization in search.
- Segment text by nonempty lines, maintain source/reference information, manually assign codes separately for two coders, and add memos.
- Codebook with definitions and basic/organizing/global theme hierarchy.
- Per-code binary Cohen's kappa; includes only segments both coders have explicitly reviewed. Independent work can use separate encrypted reviewer copies; the main project remains a shared-view, single-user application, not a simultaneous multi-user system.
- Authenticated encrypted project backups (AES-256-GCM; PBKDF2-SHA256 with 600,000 iterations, random salt and IV). No password recovery.
- Spreadsheet-compatible CSV, HTML report, browser print-to-PDF. These exports are **plaintext** and require a warning confirmation.
- Real published-article exercise: 94 excerpts, 104 actual coding assignments, 63 basic, 10 organizing and 2 global themes, editable bibliography and a personal resettable copy. No unpublished research notes, interviews or manuscripts are included. See [provenance and limitations](docs/ARTICLE-SAMPLE.md).

## Privacy and limitations
The standalone application runs in the browser with no server database, external fonts, analytics or login. The optional local companion can parse documents and make explicitly confirmed requests to configured providers; see integration instructions. Data is held in page memory, not automatically persisted. Save an encrypted backup before closing the page. Unlocked data remains visible in memory and on screen; the app cannot protect against malware, browser extensions, screenshots, OS swap or device compromise. Keep encrypted backups separately and use full-disk encryption as appropriate. The app has not undergone independent security review. See [SECURITY.md](SECURITY.md).
AI suggestions and PDF/DOCX/XLSX import require the optional companion; native Word/Excel export also requires the companion. Simultaneous multi-user collaboration and account sync are not provided. The HTML report opens in a browser and many word processors. CSV opens in spreadsheet applications. These are roadmap items, not promised features.

## Development
Node.js 20+ (tested with the installed version). No npm install is required.
```sh
npm run check
npm test
```
Source: `src/core.js` (data model); `src/app.js` (UI); `src/style.css` (layout). Read [CONTRIBUTING.md](CONTRIBUTING.md).

## Citation and feedback
[Software description draft](docs/SOFTWARE-NOTE.md) · [Pilot invitation](docs/LAUNCH.md) · [Installation](docs/INSTALL.md) · [Reviewer protocol](docs/REVIEWER.md) · [Maintainer plan](docs/MAINTENANCE.md).
Use the citation metadata in CITATION.cff. Follow the [validation plan](docs/VALIDATION.md) if volunteering to test with synthetic data. Report bugs and features through the issue templates; never attach private data.

## License
MIT for software. See LICENSE. Published article material has separate attribution and rights notes in [ARTICLE-SAMPLE.md](docs/ARTICLE-SAMPLE.md). Please do not commit private research data or credentials.

### Standalone distribution
Run `python3 scripts/build_single.py /path/to/OpenThematic.html` to create a one-file build with SHA-256 CSP hashes for its inline scripts/styles. No build dependencies. Use localhost if your browser blocks Web Crypto for file URLs.
Optional UI smoke tests: install Python Playwright and a supported Chromium, then `CHROMIUM_PATH=/path/to/chromium python3 tests/smoke.py`. The full browser CI test is separate from the core tests; verify its current result in Actions.

## Advanced analysis (v0.12)

Exact-span quotations and in-vivo coding; Boolean code queries, document groups and attributes; grouped matrices, batch coding and code merges; version-aware summary grids, paraphrases, journal and local word frequencies. See [comparison and remaining limitations](docs/COMPARISON.md).

## Release candidate assurance

See [release candidate audit and limitations](docs/RELEASE-CHECKLIST.md). Kappa defaults to original units and reports review coverage; export the contingency table and unit ledger. Report identifiers and quotation provenance are exportable. No certified methodological, security or usability validation is claimed.

## Persian & Arabic specialist lab (0.14 candidate)

See [scientific workflow and limitations](docs/PERSIAN-ARABIC-LAB.md): explicit orthography profiles, concordance, local manual concept dictionary, exact coding, n-grams, spatial relationships, descriptive comparative coverage, interactive theme graph and evidence appraisal. This is a specialist workflow, not a claim of superiority over MAXQDA.

## Guided manuscript workspace (2.0 candidate)

31 steps in Persian, Arabic and English. Create an article from a blank project; open the published exercise only when desired. Built-in professional analysis remains available. Export offline Word, HTML, Markdown, TXT, LaTeX or browser print/PDF with four configurable templates. See [article workspace documentation](docs/ARTICLE-WORKSPACE.md) for precise capabilities and limitations.
