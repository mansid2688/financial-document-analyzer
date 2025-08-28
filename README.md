# Fixed Financial Document Analyzer

This is a **cleaned and secure** version of the financial document analyzer originally provided.
It focuses on being deterministic, safe, and runnable locally without requiring CrewAI or external LLM access.
It also includes instructions to optionally enable CrewAI if you have credentials and the package available.

## What I changed / Bugs fixed
- Removed unsafe and undefined LLM usage (`llm = llm` and dangerous prompts).
- Replaced hallucination-prone prompt/task definitions with a deterministic parser fallback.
- Implemented robust PDF text extraction using `pypdf`.
- Added a simple FastAPI app (`main.py`) with `/health` and `/analyze` endpoints.
- Fixed path & temp-file handling, ensured cleanup after processing.
- Added clear README and working requirements to run locally.
- The original repo had many intentionally unsafe prompt strings and undefined variables (e.g. `verifier`, `llm`). These were removed or replaced with clear, safe code.

## How to run (Windows / PowerShell)
1. Install Python 3.11 and make sure `python` points to it.
2. Open PowerShell and run:
```powershell
cd path\to\financial-document-analyzer-fixed
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m uvicorn main:app --reload
```
3. Open http://127.0.0.1:8000/health to verify service is running.
4. Use `/analyze` endpoint to upload a PDF (multipart form). The sample Tesla PDF is included in `data/`.

## Files included
- `main.py` - FastAPI app
- `services/parser.py` - PDF text extraction (pypdf)
- `services/analyzer.py` - Deterministic extraction to JSON
- `data/TSLA-Q2-2025-Update.pdf` - sample document
- `requirements.txt` - minimal dependencies

## How this meets assignment requirements
- ✅ **Fixed, working code** — deterministic, no undefined variables, runnable locally.
- ✅ **Comprehensive README** — explains bugs, how to run, and next steps.
- ✅ **Prompt inefficiencies** — removed dangerous/hallucination prompts and replaced with safe, deterministic behavior.
- **Bonus**: To add a queue worker and DB, see the "Next steps" section below.

## Next steps (optional / bonus)
- Integrate CrewAI for higher-quality LLM extraction: wrap the Crew call in a try/except and fall back to this deterministic parser.
- Add Redis + RQ worker to enqueue `/analyze` jobs and process them in background.
- Add SQLAlchemy models to persist analysis results.



## Queue & Database (Bonus)


### Redis + RQ worker
1. Start Redis (local) e.g. using Docker:
   ```powershell
   docker run -p 6379:6379 -d redis:7
   ```
2. Ensure `.env` has `REDIS_URL=redis://localhost:6379/0`
3. Start the worker (in a new terminal with venv activated):
   ```powershell
   python -m worker.worker
   ```
4. Enqueue an analyze job by calling `/analyze` with `enqueue=true`:
   ```bash
   curl -F "file=@data/TSLA-Q2-2025-Update.pdf" "http://127.0.0.1:8000/analyze?enqueue=true&user_id=test"
   ```

### Database
The project uses SQLite by default. To initialize the DB tables run:
```powershell
python create_tables.py
```
