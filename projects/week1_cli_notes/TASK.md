# Week 1 Build: CLI Notes Manager (Python)

## Goal
Build a command-line notes/task manager that persists data to JSON.

## Requirements (MVP)
- Commands: `add <text>`, `list`, `delete <id>`, `help`, `exit`
- Data stored in `notes.json` (list of notes with `id`, `text`, `created_at`)
- Handles bad input gracefully (no crashes)
- Runs with: `python notes.py`

## Stretch (after MVP works)
- `done <id>` / mark complete
- Search by keyword
- 5+ unit tests (`tests/test_notes.py`)

## FDE habit
Write a 5-line spec at top of your README: problem, user, inputs/outputs, constraints, success criteria.

## Done when
- Manual demo works
- Bad input tested
- README with run steps
