from pathlib import Path
from datetime import datetime
import os

import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse, JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles

from curriculum import CURRICULUM

def _load_dotenv(path: Path) -> None:
    if not path.exists():
        return
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip().lstrip("\ufeff")
        v = v.strip().strip('"').strip("'")
        if k and k not in os.environ:
            os.environ[k] = v


BASE_DIR = Path(__file__).resolve().parent
WORKSPACE = BASE_DIR.parent
PROGRESS_PATH = WORKSPACE / "PROGRESS.md"
STATIC_DIR = BASE_DIR / "static"
_load_dotenv(BASE_DIR / ".env")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite").strip()

app = FastAPI(title="AI Tutor")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


def get_today_plan() -> dict:
    week1 = CURRICULUM["weeks"][0]
    return {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "week": week1["id"],
        "title": week1["title"],
        "dsa": "Big-O + Arrays/Hashing. Implement dsa/week1_two_sum.py (your solution first).",
        "build": "Build MVP: projects/week1_cli_notes/notes.py (add/list/exit + JSON save/load).",
        "review": "Log evidence + weak spots in PROGRESS.md.",
    }


def load_progress_summary() -> dict:
    summary = {"exists": PROGRESS_PATH.exists(), "lines": 0, "completed": 0, "pending": 0}
    if not PROGRESS_PATH.exists():
        return summary
    text = PROGRESS_PATH.read_text(encoding="utf-8")
    lines = [l for l in text.splitlines() if l.strip()]
    summary["lines"] = len(lines)
    summary["completed"] = text.count("- [x]")
    summary["pending"] = text.count("- [ ]")
    return summary


@app.get("/api/status")
def status():
    return {
        "ok": True,
        "workspace": str(WORKSPACE),
        "progress_exists": PROGRESS_PATH.exists(),
        "chat_provider": "gemini",
        "gemini_configured": bool(GEMINI_API_KEY),
        "model": GEMINI_MODEL,
    }


@app.get("/api/bootstrap")
def bootstrap():
    return {
        "curriculum": CURRICULUM,
        "today": get_today_plan(),
        "summary": load_progress_summary(),
        "chat": {"provider": "gemini", "configured": bool(GEMINI_API_KEY), "model": GEMINI_MODEL},
    }


@app.post("/api/chat")
async def chat_api(payload: dict):
    message = (payload.get("message") or "").strip()
    model = (payload.get("model") or GEMINI_MODEL).strip() or GEMINI_MODEL
    if not message:
        return JSONResponse({"error": "Message is required."}, status_code=400)
    if not GEMINI_API_KEY:
        return JSONResponse(
            {
                "error": "Gemini API key not configured.",
                "hint": "Set GEMINI_API_KEY in your environment (or app/.env) and restart the server.",
            },
            status_code=503,
        )

    system = (
        "You are a helpful AI assistant and tutor. "
        "Answer the user's questions clearly and directly on any topic they ask about. "
        "When helping with coding or learning (DSA, Python, AI engineering, agentic AI, FDE), be practical and give examples when useful. "
        "Be concise when possible, and give detailed explanations when needed."
    )
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    body = {
        "system_instruction": {"parts": [{"text": system}]},
        "contents": [{"role": "user", "parts": [{"text": message}]}],
        "generationConfig": {"temperature": 0.4, "maxOutputTokens": 800},
    }
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(url, params={"key": GEMINI_API_KEY}, json=body)
            if resp.status_code != 200:
                detail = resp.text[:600]
                hint = "Check GEMINI_API_KEY, model name, and API access/billing status."
                if resp.status_code == 429:
                    hint = "Rate limit/quota hit. Wait a bit or check your Gemini quota."
                return JSONResponse({"error": "Gemini API error.", "detail": detail, "hint": hint}, status_code=502)
            data = resp.json()
            candidates = data.get("candidates") or []
            parts = (((candidates[0] or {}).get("content") or {}).get("parts") or []) if candidates else []
            answer = "\n".join([p.get("text", "") for p in parts if isinstance(p, dict)]).strip()
            return {"reply": answer or "(empty response)", "model": model, "provider": "gemini"}
    except httpx.RequestError as e:
        return JSONResponse({"error": f"Network error: {e}", "hint": "Check internet connection."}, status_code=502)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/sw.js")
def service_worker():
    return FileResponse(STATIC_DIR / "sw.js", media_type="application/javascript")


@app.get("/{full_path:path}")
def spa_fallback(full_path: str):
    # Never shadow API/static
    if full_path.startswith("api") or full_path.startswith("static"):
        return JSONResponse({"error": "Not found"}, status_code=404)
    index = STATIC_DIR / "index.html"
    return FileResponse(index)
