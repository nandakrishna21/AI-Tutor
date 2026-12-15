# AI Tutor App (Local MVP)

Local web app for your 8-week DSA + AI Engineering + Agentic AI + FDE plan.

## What it includes
- **Dashboard:** renders `../ROADMAP.md` and `../PROGRESS.md`, shows today's plan.
- **Chat Tutor:** local chat UI that calls Ollama (`http://localhost:11434`) for Socratic tutoring.

## Run (Windows PowerShell)
```powershell
cd "F:\AI tutor\app"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python -m uvicorn main:app --reload --port 8000
```
Open: http://localhost:8000

## Chat (optional, for LLM tutor)
1. Install Ollama: https://ollama.com/
2. Pull a model: `ollama pull llama3.2`
3. Ensure Ollama is running, then use the Chat page.

Dashboard works without Ollama.

## Notes
- This is an MVP teaching tool (not production hardened).
- Next upgrades (as you learn): auth, DB-backed progress, task scheduler, RAG over your notes, agent tool traces.
