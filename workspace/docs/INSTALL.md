# Install and run locally
OpenThematic is a portable browser application, not a signed native executable. Windows, macOS and Linux can use a modern browser and Python 3.10+.

1. Download the tagged source zip at https://github.com/SeyyedAliMarandi/OpenThematic/releases and extract it to a clean application-only folder. Keep research files in a different folder.
2. In Windows PowerShell, run `py -3 scripts/local_server.py`. On macOS/Linux, run `python3 scripts/local_server.py`. Open http://127.0.0.1:8765/. No sign-in or cloud key is needed for offline coding.
3. For optional PDF/Word/Excel import and Word/Excel export, install the packages in requirements.txt in a virtual environment. See INTEGRATIONS.md. The server serves only allowlisted application assets, never your whole disk.
4. Save an encrypted backup before closing the page. Stop the local server with Ctrl+C. For public testing use synthetic data.
5. Optional cloud AI/translation require an explicit startup flag, credentials and confirmation for each request. Do not enable them for sensitive studies without institution-approved arrangements.

PDF import uses text extraction, not OCR; files with pages without extractable text are rejected explicitly. Spreadsheet import rejects sheets exceeding 5,000 rows or 100 columns; cached values, not formulas, are imported. Word import covers body paragraphs and table rows, not every embedded object, footnote or header. Compare imported text against the source before analysis.

The cross-platform instructions are provided as portable source; signed installers have not been built or independently tested on all three platforms.
