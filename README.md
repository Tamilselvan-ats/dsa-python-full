# Personal Coding Academy — Python + DSA + SWE Preparation

A full-stack personal programming education platform combining a concept-first **19-chapter Python Mastery Academy** (anchored to *The Python Foundations & Language Mastery Handbook*), a **15+ module DSA Academy**, an **isolated browser-based Python coding playground** (Pyodide + Web Worker), **spaced revision**, **career preparation tracks**, and an **optional server-side AI tutor**.

---

## Architecture

- **Backend:** Python, FastAPI, Pydantic, SQLAlchemy ORM, SQLite (`backend/academy.db`).
- **Frontend:** React 19, TypeScript, Vite, Tailwind CSS v4, dark charcoal/black theme with restrained yellow accent (`#FACC15`).
- **Code Execution (Milestone 4):** Monaco Editor + Pyodide inside an isolated Web Worker with configurable timeout guard. Learner code never runs on the FastAPI server.
- **Optional AI Tutor (Milestone 6):** Server-side adapter reading API keys strictly from repo-root `.env` (`GEMINI_API_KEY`, etc.). Zero secrets are ever sent to the frontend or stored in `localStorage`. The complete core platform works without any API key.

```text
dsa-python-full/
├── backend/
│   ├── app/
│   │   ├── config.py          # Pydantic Settings (.env, server-side only)
│   │   ├── database.py        # SQLAlchemy + SQLite PRAGMA foreign_keys
│   │   ├── main.py            # FastAPI entrypoint + startup DB init/seed
│   │   ├── models/            # Normalized ORM schema
│   │   ├── schemas/           # Pydantic API models
│   │   ├── routers/api.py     # REST endpoints (/api/v1/*)
│   │   ├── services/          # mastery_engine, seeder, analytics_service
│   │   └── content/           # Canonical Python, DSA & career curriculum seeds
│   ├── tests/                 # pytest test suite
│   └── requirements.txt
├── frontend/
│   └── src/                   # React + TS UI (all 10 connected sections)
├── docs/                      # Drop Python_Foundations_and_Language_Mastery_Handbook.docx here
├── .env.example
└── README.md
```

---

## Quick Start (Windows PowerShell)

### 1. Environment Configuration
Copy `.env.example` to `.env` (already present if initialized) and optionally configure `GEMINI_API_KEY` for Milestone 6 AI tutoring. Leave it blank to run strictly offline of AI APIs.

### 2. Backend Setup & Run
```powershell
# Create virtual environment (if not already created)
python -m venv backend\.venv

# Install dependencies
backend\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt

# Run backend API (http://127.0.0.1:8000, Swagger docs at /docs)
backend\.venv\Scripts\uvicorn.exe app.main:app --app-dir backend --reload --port 8000
```

> **Note:** On Windows systems where `python` points to a restricted Microsoft Store stub, invoke your installed interpreter directly (e.g. `C:\Users\<you>\AppData\Local\Python\bin\python.exe -m venv backend\.venv`).

### 3. Frontend Setup & Run
```powershell
npm --prefix frontend install
npm --prefix frontend run dev
```
Open `http://localhost:5173`. Vite proxies `/api` requests to `http://127.0.0.1:8000`.

### 4. Tests & Build Verification
```powershell
# Backend tests
backend\.venv\Scripts\pytest.exe backend\tests -v

# Frontend typecheck & production build
npm --prefix frontend run build
```

---

## Milestone Status

- [x] **Milestone 1 — Foundation & Base Platform:** Complete repo architecture, normalized SQLite schema, idempotent curriculum seeding, evidence-gated mastery engine, FastAPI REST API, React + TS + dark charcoal/yellow UI across all 10 sections, live Dashboard, Settings, JSON backup export/import, and automated pytest checks.
- [x] **Milestone 2 — Python Mastery Academy:** All 19 canonical handbook chapters (108 fully populated interactive topic units), all 11 standard-library modules + built-ins in Ch 15, Chapter 19 mastery checklist (33 items with evidence verification), all 6 mini-projects with starter code + reference solutions + DB persistence, appendix quick module index, 14 official Python docs links, server-side assessment grading with automatic mistake logging & spaced revision scheduling, and the full 6-stage Teaching Engine UI.
- [x] **Milestone 3 — DSA Academy:** All 15 core modules + Module 16 advanced extensions (`91` interactive topics) with intuition-first explanations, interactive step-by-step Visual Dry-Run Player, brute-force vs optimal Python comparisons, edge-case checklists, assessments, and `21` original curated **Problem Practice Library** problems (Easy/Medium/Hard with visible + hidden test cases verified by pytest, progressive hints, saved personal notes, and verified external links).
- [x] **Milestone 4 — Coding Playground & Evaluation:** Monaco Editor (`@monaco-editor/react`), isolated Pyodide Web Worker (`frontend/public/pyodide.worker.js`) with configurable timeout termination/recovery (zero server-side code execution), Run / Reset / custom stdin / execution timing (ms) / presets, one-click "Run in Playground" from lessons, and full sample + hidden test-case grading inside Problem Detail connected directly to SQLite submissions, streaks, mistakes, and spaced revision.
- [x] **Milestone 5 — Revision, Analytics & Career Prep:** Manual SM-2 revision scheduling & deletion, manual mistake logging & resolve/reopen toggles, Python & DSA category mastery rollups, problem accuracy by difficulty (Easy/Medium/Hard), independent vs hinted accepted solve ratio, weakest-topic ranking, persistent career track notes, and an interactive timed **Mock Interview Workspace** (30m/45m countdown, self-rubric checklist, saved debriefs) across all 5 round types.
- [x] **Milestone 6 — Optional AI Personal Tutor:** Secure server-side multi-provider LLM adapter (`GEMINI_API_KEY` from `.env`, plus OpenAI-compatible, Anthropic, and local Ollama — zero secrets ever sent to the frontend), all **12 Socratic mentor modes**, DB grounding (topic / problem / weakest topics), explicit **AI Supplementary** vs **Verified Curriculum** source badges, persistent `ai_conversations` threads, graceful offline guidance without an API key, and strict zero-auto-mastery rule.
- [x] **Milestone 7 — QA, Polish & Documentation:** Secret-hygiene audit (`0` leaks across `frontend/` and `backend/`), live Uvicorn HTTP E2E sweep across every API route, clean `backend/academy.db` inventory check (`19` Python chapters / `108` topics, `16` DSA modules / `91` topics, `21` curated problems, `6` mini-projects, `33` checklist items, `14` career tracks & mock rounds, `0%` honest initial progress), UI polish, `22/22` pytest checks, and clean TypeScript/Vite production build.

## Content & Quality Inventory

| Area | Seeded Content |
| --- | --- |
| Python Mastery Academy | 19 canonical handbook chapters • 108 interactive topic units • 11 stdlib modules + built-ins • 33 checklist items • 6 mini-projects • 14 official Python 3 docs links |
| DSA Academy | 15 core modules + Module 16 advanced extensions • 91 intuition-first lessons with dry-run player & brute-force vs optimal comparisons |
| Practice Arena | 21 original Easy/Medium/Hard problems with visible + hidden tests (all reference solutions verified by pytest), 3 progressive hints, saved notes |
| Career Preparation | 9 SWE tracks + 5 mock interview round types with 30m/45m countdown workspace & saved debriefs |
| AI Personal Tutor | 12 Socratic mentor modes • Gemini / OpenAI-compat / Anthropic / Ollama • server `.env` only • graceful offline guidance |

---

## Canonical Handbook Note

Place the original `Python_Foundations_and_Language_Mastery_Handbook.docx` in `docs/` if you want it versioned alongside the repo for cross-checking embedded formatting or diagrams.
