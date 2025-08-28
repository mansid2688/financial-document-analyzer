
# CHANGELOG

## v1.0.0 - Fixed & Feature-upgraded (2025-08-28)

### Summary
This release fixes deterministic bugs in the original homework repository and adds optional queue + DB features for concurrent processing and persistence.

### Files added / modified
- **main.py**
  - Replaced brittle original runner with a stable FastAPI app.
  - Added `/health` and `/analyze` endpoints with safe temp-file handling and cleanup.

- **services/parser.py**
  - New: robust PDF extraction using `pypdf`.

- **services/analyzer.py**
  - New: deterministic extraction logic to find common financial fields (revenue, net income, assets, liabilities, equity).

- **services/storage.py**
  - New: SQLAlchemy-backed persistence helpers and DB init function.

- **db/session.py**, **db/models.py**
  - New: SQLAlchemy session and `Analysis` model for storing results.

- **worker/worker.py**, **worker/worker_tasks.py**
  - New: RQ worker and background task implementation to process enqueued jobs.

- **services/llm.py**
  - New: safe CrewAI scaffold for optional LLM integration (no external calls by default).

- **queue_helper.py**
  - New: simple RQ queue wrapper.

- **create_tables.py**
  - New: script for initializing SQLite DB schema.

- **requirements.txt**
  - Updated: includes `redis`, `rq`, `SQLAlchemy`, and other minimal libs.

- **README.md**
  - Rewritten: setup, run, test instructions, plus guidance for enabling queue and LLM.

### Deterministic bugs fixed
- Removed undefined variables (`llm = llm`), missing imports (`verifier`), and hallucination-prone prompts.
- Replaced fragile relative file paths with temp-file usage and deterministic cleanup.
- Prevented crashes by adding try/except blocks around file & DB operations.
- Ensured parser returns deterministic JSON (fallback if LLM is unavailable).

### Prompt inefficiencies fixed
- Removed unbounded/hallucinatory task descriptions and replaced with:
  - Deterministic parser as default.
  - If LLM enabled, recommend a strict JSON-schema system prompt and `temperature=0`.

### How to run
See README.md for full step-by-step instructions (Windows & macOS/Linux).
