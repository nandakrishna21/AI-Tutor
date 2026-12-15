from pathlib import Path
from datetime import datetime

import httpx
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from curriculum import CURRICULUM

try:
    import markdown as md
except Exception:
    md = None

BASE_DIR = Path(__file__).resolve().parent
WORKSPACE = BASE_DIR.parent
ROADMAP_PATH = WORKSPACE / "ROADMAP.md"
PROGRESS_PATH = WORKSPACE / "PROGRESS.md"

app = FastAPI(title="AI Tutor")
app.mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static")
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


def render_markdown(path: Path) -> str:
    if not path.exists():
        return "<p>File not found.</p>"
    text = path.read_text(encoding="utf-8")
    if md is None:
        escaped = (
            text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
        )
        return f"<pre>{escaped}</pre>"
    return md.markdown(text, extensions=["tables", "fenced_code"])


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


def get_week(week_id: int) -> dict | None:
    for w in CURRICULUM["weeks"]:
        if w["id"] == week_id:
            return w
    return None


def load_progress_summary() -> dict:
    summary = {"exists": PROGRESS_PATH.exists(), "lines": 0, "completed": 0}
    if not PROGRESS_PATH.exists():
        return summary
    text = PROGRESS_PATH.read_text(encoding="utf-8")
    lines = [l for l in text.splitlines() if l.strip()]
    summary["lines"] = len(lines)
    summary["completed"] = text.count("- [x]")
    summary["pending"] = text.count("- [ ]")
    return summary


@app.get("/", response_class=HTMLResponse)
def dashboard(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "curriculum": CURRICULUM,
            "today": get_today_plan(),
            "summary": load_progress_summary(),
            "active_page": "dashboard",
            "selected_week": 1,
        },
    )


@app.get("/week/{week_id}", response_class=HTMLResponse)
def week_detail(request: Request, week_id: int):
    week = get_week(week_id) or get_week(1)
    return templates.TemplateResponse(
        "week.html",
        {
            "request": request,
            "curriculum": CURRICULUM,
            "week": week,
            "active_page": "dashboard",
        },
    )


@app.get("/roadmap", response_class=HTMLResponse)
def roadmap_page(request: Request):
    return templates.TemplateResponse(
        "roadmap.html",
        {
            "request": request,
            "roadmap_html": render_markdown(ROADMAP_PATH),
            "progress_html": render_markdown(PROGRESS_PATH),
            "active_page": "roadmap",
        },
    )


@app.get("/chat", response_class=HTMLResponse)
def chat_page(request: Request):
    return templates.TemplateResponse(
        "chat.html",
        {
            "request": request,
            "active_page": "chat",
            "ollama_url": "http://localhost:11434",
        },
    )


@app.get("/api/status")
def status():
    return {
        "ok": True,
        "workspace": str(WORKSPACE),
        "roadmap_exists": ROADMAP_PATH.exists(),
        "progress_exists": PROGRESS_PATH.exists(),
    }


@app.post("/api/chat")
async def chat_api(payload: dict):
    message = (payload.get("message") or "").strip()
    model = (payload.get("model") or "llama3.2").strip()
    if not message:
        return JSONResponse({"error": "Message is required."}, status_code=400)

    system = (
        "You are a strict but supportive AI/Agentic/FDE tutor. "
        "The student is an absolute beginner in Python on an 8-week plan. "
        "Use Socratic hints first, do not dump full solutions unless asked. "
        "Be concise and practical."
    )
    try:
        async with httpx.AsyncClient(timeout=60.0) as client:
            resp = await client.post(
                "http://localhost:11434/api/chat",
                json={
                    "model": model,
                    "messages": [
                        {"role": "system", "content": system},
                        {"role": "user", "content": message},
                    ],
                    "stream": False,
                },
            )
            if resp.status_code != 200:
                return JSONResponse(
                    {
                        "error": "Ollama responded with an error.",
                        "detail": resp.text[:500],
                        "hint": "Make sure Ollama is running and the model is pulled.",
                    },
                    status_code=502,
                )
            data = resp.json()
            answer = (data.get("message") or {}).get("content", "").strip()
            return {"reply": answer or "(empty response)", "model": model}
    except httpx.ConnectError:
        return JSONResponse(
            {
                "error": "Cannot connect to Ollama at http://localhost:11434.",
                "hint": "Install/start Ollama, then pull a model (e.g. `ollama pull llama3.2`). Dashboard still works without chat.",
            },
            status_code=503,
        )
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)
