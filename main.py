from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import JSONResponse
from pathlib import Path
import tempfile, uuid, traceback, json

from services.parser import extract_text_from_pdf
from services.analyzer import analyze_text_to_json
from services.storage import init_db, save_result
from app_config import settings

# Optional queue
try:
    from queue_helper import q as rq_queue
    QUEUE_ENABLED = True
except Exception:
    rq_queue = None
    QUEUE_ENABLED = False

app = FastAPI(title="Fixed Financial Document Analyzer (with optional queue & DB)")

@app.on_event('startup')
def startup_event():
    init_db()

@app.get("/health")
def health():
    return {"status": "ok", "message": "Service is healthy", "queue_enabled": QUEUE_ENABLED}

@app.post("/analyze")
async def analyze(file: UploadFile = File(...), user_id: str = "anonymous", enqueue: bool = False):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")

    tmpdir = Path(tempfile.gettempdir()) / "fin_analyzer"
    tmpdir.mkdir(parents=True, exist_ok=True)
    file_path = tmpdir / f"{uuid.uuid4()}_{file.filename}"
    try:
        with open(file_path, "wb") as f:
            content = await file.read()
            f.write(content)

        # If user asked to enqueue and queue available, push job
        if enqueue and QUEUE_ENABLED:
            job = rq_queue.enqueue('worker_tasks.process_file', str(file_path), user_id, file.filename)
            return JSONResponse({"status": "enqueued", "job_id": job.get_id()})

        text = extract_text_from_pdf(file_path)

        # Try LLM first (if implemented); otherwise deterministic parser
        from services.llm import call_llm
        llm_result = call_llm(text)
        if llm_result:
            result = llm_result
        else:
            result = analyze_text_to_json(text)

        # persist result
        save_id = save_result(user_id, file.filename, result)
        result['_saved_id'] = save_id

        # save copy to outputs
        out_path = Path("outputs")
        out_path.mkdir(exist_ok=True)
        (out_path / f"{uuid.uuid4()}.json").write_text(json.dumps(result, indent=2))

        return JSONResponse(result)
    except Exception as e:
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Failed to analyze document: {str(e)}")
    finally:
        try:
            if file_path.exists():
                file_path.unlink()
        except Exception:
            pass

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=True)
