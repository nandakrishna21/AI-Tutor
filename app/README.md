# AI Tutor App (Ready MVP)

Local/mobile-friendly web app for the 8-week DSA + AI Engineering + Agentic AI + FDE plan.

## Features
- 8-week roadmap dashboard (DSA + AI Eng + Agentic AI + FDE) with resources
- Dark/light mode (saved locally)
- Redux state management (Redux Toolkit) for UI/data/chat/theme
- Gemini-powered chat tutor (Socratic hints, no full solution dump)
- Mobile-responsive UI + bottom nav + PWA manifest/service worker (installable)

## Run (Windows PowerShell)
```powershell
cd "F:\AI tutor\app"
python -m pip install -r requirements.txt
# add your key:
Copy-Item .env.example .env
# edit .env -> GEMINI_API_KEY=...
python -m uvicorn main:app --host 0.0.0.0 --port 8010
```
Open:
- PC: http://localhost:8010
- Phone (same Wi-Fi): http://<your-pc-ip>:8010 (example: http://172.23.160.1:8010)

## Gemini setup
- Get a key from Google AI Studio (free tier available).
- Set in `app/.env`: `GEMINI_API_KEY=...` (optional `GEMINI_MODEL=gemini-2.0-flash`)
- Restart server after changing `.env`.
- Never commit `.env`.

## Use on mobile
1. **Easiest (PWA):** open the app URL on phone browser (same Wi-Fi) -> browser menu -> “Add to Home Screen / Install app”.
2. **Native wrapper (optional):** wrap this web app with Capacitor (Android/iOS) or Tauri mobile later; backend can stay same or be hosted.

## Notes
- No Node build required (frontend served from `app/static`, uses ESM + Redux Toolkit).
- Chat needs internet + valid Gemini key; roadmap/dashboard works offline after first load (basic PWA cache).