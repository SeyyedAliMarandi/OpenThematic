# Integrations / اتصال منابع و هوش مصنوعی

## Public web and standalone use
The public web app supports local file selection for UTF-8 TXT, Markdown, CSV (Text column, optional Reference), RIS and CSL JSON bibliography exports. Multiple files can be selected. Zotero, Mendeley, EndNote and other managers can exchange records through supported export formats; this is **file exchange**, not account synchronization. Bibliographic records contain metadata only; attach authorized text separately. PDF, DOCX and XLSX extraction and online integrations require the optional local companion.

## Local companion
From the downloaded source directory, run:
```sh
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python scripts/local_server.py
```
Open http://127.0.0.1:8765 and use **Import documents & references** or **Integrations & AI**. The server binds to loopback, validates Host, Origin and a same-origin token, serves only allowlisted static files, processes in memory, and does not log requests or store projects. Do not expose it on the network. The optional libraries parse text-layer PDF (page anchors), DOCX paragraphs and table rows, and XLSX values (sheet/row anchors, first 100 columns and 5000 rows per sheet). Files are capped at 20 MB, extracted text at 2 million characters; scanned PDF needs separate OCR, and complex layouts, equations, tables, RTL extraction and original formatting may be imperfect. Original binaries are not stored in backups. Review extraction against the source.

## Scholarly sources
Crossref and DataCite searches return up to ten public bibliographic metadata records. Only the query is sent to the selected registry after confirmation; do not enter unpublished titles or private queries. Import individual results into the catalogue. Metadata is not the full text or guaranteed correct. No paywalls are bypassed. Search adapters were tested with mocked responses, not live API calls in this build environment.

Official API references:
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/
- https://support.datacite.org/docs/rest-api

## Local AI with Ollama
Install Ollama from its official source, download a local model of your choice and disable its cloud features (`OLLAMA_NO_CLOUD=1` or `disable_ollama_cloud: true` in its configuration, then restart). Start the local service on 127.0.0.1:11434. In Integrations, select Ollama and enter the installed model identifier. Open a segment in Coding, request suggestions, inspect the confirmation, and review each label and reason. Only accepted suggestions are added/applied; no agreement review is marked automatically.

Reference: https://docs.ollama.com/faq

## Optional OpenAI API connection
Cloud AI is disabled by default. It requires a separate OpenAI API account/key and API billing; a ChatGPT subscription does not provide free API usage. Never enter an API key in the browser or commit it to GitHub. Set `OPENAI_API_KEY` in your local shell using a secure secret-management approach, then launch:
```sh
python scripts/local_server.py --enable-cloud-ai
```
Select OpenAI, enter a valid API model ID, select a segment, and explicitly confirm. The selected segment and up to 50 code definitions are sent to the OpenAI API with `store: false`; that setting is **not** a guarantee of zero data retention. Provider terms, costs and data policies apply. Do not transmit confidential research; use local-only mode instead. No external API was called using a real key for development; adapter request and response behavior is tested with mocks. No private research is included in the repository.

Reference: https://developers.openai.com/api/docs/guides/migrate-to-responses

## فارسی
- نسخه وب: TXT، Markdown، CSV، RIS و CSL JSON؛ فایل‌ها در حافظه پردازش می‌شوند.
- نسخه محلی: با دستور بالا قابلیت ورود PDF متنی، Word و Excel، جست‌وجوی Crossref و DataCite و اتصال Ollama فعال می‌شود.
- هوش مصنوعی ابری فقط در صورت فعال‌سازی صریح، کلید API جداگانه و تأیید هر بار قابل استفاده است؛ هزینه API جداگانه است.
- کدهای پیشنهادی باید توسط پژوهشگر بازبینی و تأیید شوند؛ کدگذاری هوشمند مستقل یا تأیید خودکار کاپا نیست.
- برای اسناد حساس از حالت آفلاین یا Ollama محلی با غیرفعال کردن امکانات ابری استفاده کنید.
- استخراج فایل اسکن‌شده نیازمند OCR جداگانه است. قالب اصلی سند ذخیره نمی‌شود.

## Google Cloud Translation and AI visuals (v0.4)
Translation uses the official Cloud Translation Basic v2 API, not an unofficial scraping service. Enable Translation on your own Google Cloud project, configure billing and place the API key in the local environment as `GOOGLE_TRANSLATE_API_KEY`; launch `python scripts/local_server.py --enable-google-translate`. Choose a source, target language and scope; after explicit confirmation only the selected source segments are transmitted. Each request is limited to 128 segments and 24,000 characters; longer sources require smaller sections. Original text and references remain unchanged. Machine translations are stored alongside originals in encrypted project backups and require human review. https://docs.cloud.google.com/translate/docs/reference/rest/v2/translate

The Visual Studio can render bar, column and doughnut charts locally from code frequency, coverage or co-occurrence. AI chart recommendation sends only numerical aggregate arrays, not labels, research titles or excerpts. The model recommends a layout; actual values remain calculated locally. For AI illustration generation, enable OpenAI cloud AI as described above; supported image model selection is separate from the text model. Only the free-text prompt is transmitted after confirmation. The PNG is held in the current page and can be downloaded; generated illustrations are not empirical findings. Provider image/translation requests have been tested with mocks only; live keys were not used. https://developers.openai.com/api/docs/guides/image-generation

## Citations and settings
Seven basic citation patterns are provided for common sources (APA-style, Chicago author–date, MLA-style, Harvard, IEEE-style, Vancouver and Persian author–date). These are lightweight templates, not a fully compliant CSL processor; editorial review is necessary for precise punctuation, names, title capitalization, special source categories, repeated-author years, language-specific conventions and italics. Source metadata can be edited. The citation page builds in-text citations with an optional locator and exports a plain-text bibliography; the selected segment also displays an automatically formatted citation. Numerical citations use project source order, not a manuscript's first-citation order.

Project settings include interface language, light/dark theme, display density, citation pattern, default translation language and chart type. Preferences travel in the encrypted project file; API keys never do.

### Native evidence reports (v0.5)
The report screen offers Word (.docx) and Excel (.xlsx) through the same loopback companion. It creates files in memory, returns them to the browser and does not contact external providers. The exports are **not encrypted**. Reports accept up to 5,000 rows, 2 million characters total and 32,767 characters per cell; use HTML for longer excerpts. Spreadsheet values are written as literal strings, not executable formulas. Review formatting before scientific publication.
