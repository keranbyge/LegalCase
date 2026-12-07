# LegalEase AI
Intelligent Legal Document Analysis and Plain-Language Interpretation Using Grounded RAG

## Start (Windows PowerShell)
Use Python 3.11 or 3.12, preferably 3.11. Extract ONE archive into its own directory and open a terminal in that directory. The archives are cumulative; never run them as independent services.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
```
If PowerShell blocks activation, use `.\.venv\Scripts\python.exe` in place of `python` and avoid changing system policy. On macOS/Linux use `python3 -m venv .venv` and `source .venv/bin/activate`, then `cp .env.example .env`.

Install Tesseract OCR separately (Ubuntu: `sudo apt-get install tesseract-ocr`; Windows: install a trusted distribution linked from https://tesseract-ocr.github.io/tessdoc/Installation.html and set `TESSERACT_CMD=C:\Program Files\Tesseract-OCR\tesseract.exe` in .env if not on PATH). Run `tesseract --version`. English OCR is default. Set `OCR_LANG` only to installed language packs. First embedding run downloads all-MiniLM-L6-v2; internet and disk space are necessary. No LLM calls are made during extraction or indexing.

## Real GCP integration (M3 onwards)
1. Use your team's Google Cloud project, enable billing as appropriate and the Vertex AI API. Ensure your account has the needed Vertex AI permissions. Install Google Cloud CLI if necessary.
2. Run `gcloud auth application-default login` and `gcloud config set project YOUR_PROJECT_ID`. If required, run `gcloud auth application-default set-quota-project YOUR_PROJECT_ID`.
3. Edit `.env`: set `GOOGLE_CLOUD_PROJECT` to the actual project ID, `GOOGLE_CLOUD_LOCATION` to a supported location (default global), and `GEMINI_MODEL` to a currently enabled Gemini model ID shown in your project's Vertex AI Model Garden. A model ID is intentionally not guessed or hardcoded; model availability changes. Use actual project/model values, not the names in this documentation.
4. The code uses the Google Gen AI SDK with `vertexai=True`, Application Default Credentials and JSON output. No API keys are bundled. Calls may incur charges. The application sends selected or batched document text to your Google Cloud project, only after consent. No OpenAI fallback or synthetic AI response is implemented; Gemini on Vertex AI is the selected provider.

References: https://github.com/googleapis/python-genai ; https://cloud.google.com/docs/authentication/provide-credentials-adc ; https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2 ; https://cookbook.chromadb.dev/core/collections/

## Run by milestone
- M1: `python -m legalease.cli config` (shows configuration status, no credentials exposed).
- M2: `python -m legalease.cli extract --file samples/Apache-2.0.txt` and `python -m legalease.cli index --file samples/Apache-2.0.txt` (real embeddings and retrieval; needs model download).
- M3: `python -m legalease.cli ask --file samples/Apache-2.0.txt --question "What are the conditions for redistribution?"` and `python -m legalease.cli analyze --file samples/Apache-2.0.txt` (requires GCP).
- M4/M5: `python -m streamlit run app.py` (browser at http://localhost:8501). Upload a real file, confirm consent, Extract and index, Generate grounded analysis, inspect evidence, ask questions and export. The reports module is included in M4 to satisfy UI integration and owned by the lead for M5.
- M5: `python -m pytest -q`; `python -m tests.live_check` and optionally `python -m tests.live_check --full` (actual embedding/model calls and generated reports; paid cloud requests). Use `--file` for an authorized real contract. See docs/VALIDATION.md.

## Data
Two real, publicly distributed legal license texts are bundled, unchanged from the Debian common-licenses files. No fabricated agreements, dummy data, hardcoded answers, or precomputed scores. See samples/SOURCES.md. For a contract-specific demonstration use an authorized real rental, service, or employment agreement; redact personal identifiers as needed before uploading. The included licenses are not private executed rental/employment agreements. Testing creates PDF and DOCX representations of actual public license text; the scanned PDF test rasterizes that same real text. This is a format conversion test, not a claim of having obtained an original scanned contract.

## Limitations and privacy
English-first. PDF citations use original pages; DOCX uses paragraphs/table rows, TXT uses line spans, since those formats lack reliable fixed page numbers. DOCX embedded images, headers, footnotes and complex structures are not covered. OCR errors and reading-order errors remain possible; visually verify source. Chunking is rule-based, not a complete legal parser. Analysis is batched across all chunks, not a whole-document legal reasoning guarantee. Q&A retrieves top eight chunks and answers independently; chat history is displayed but not used to resolve follow-up references. Exact normalized quote checks reject nonexistent/mismatched citations; they do not prove that generated interpretations logically follow. Risk labels are heuristic review priorities. No item does not prove absence. Relative or ambiguous deadlines are not forced into a calendar date. Reports contain the analysis, not chat history. The app is not a lawyer and not a secure public multi-tenant production service.

Each indexed document has a randomly named Chroma collection; app session state retains only its own handle. Use Delete current document and index before ending a session; disconnect/crash may leave persistent data, and deletion does not guarantee physical erasure. Keep the persistence path private, limit server access, encrypt storage as appropriate, implement retention and access controls before external deployment. No authentication or external user accounts are provided. No legal advice. Do not publicly deploy with real sensitive contracts without review.
# LegalCase
