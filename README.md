# AutoApply

**Semantic job-application autofill for Greenhouse, Lever, Workday, and LinkedIn Easy Apply.**

Chrome extension + FastAPI backend + tracking dashboard. Built as a portfolio project where **field-matching quality and observability** matter as much as the feature working.

> Local-first · confidence-scored fills · accuracy tracked across platforms

---

## Problem

Applying to jobs means re-typing the same name, email, LinkedIn, work history, and custom answers into slightly different forms on four major ATS platforms. Existing autofill tools either:

- rely on brittle CSS selectors that break when the site redesigns, or
- fill aggressively with no visibility into whether the match was correct

AutoApply treats matching as a **scored classification problem** and logs every decision so accuracy can be measured, not guessed.

---

## Architecture

```
┌─────────────────┐     messages      ┌──────────────────────┐
│  Content Script │ ◄───────────────► │ Background SW        │
│  (per tab)      │                   │  - active profile    │
│  - detect fields│                   │  - semantic matcher  │
│  - execute fill │                   │  - fill logs         │
└─────────────────┘                   │  - storage gateway   │
         ▲                            └──────────┬───────────┘
         │                                       │
┌────────┴────────┐                              │ opt-in sync
│     Popup       │                              ▼
│  Autofill / Log │                   ┌──────────────────────┐
└─────────────────┘                   │ FastAPI + SQLite     │
                                      │  variants · apps     │
                                      │  accuracy stats      │
                                      └──────────┬───────────┘
                                                 │
                                      ┌──────────▼───────────┐
                                      │ Dashboard            │
                                      │  portfolio metric    │
                                      │  per-site accuracy   │
                                      └──────────────────────┘
```

**Local-first:** the active resume profile lives in `chrome.storage.local`. Cloud sync is an explicit user action, never automatic.

---

## The interesting part: field matching

Primary strategy is **semantic label matching**, not CSS selectors.

1. For every form control, collect rich context: label text, `name`, placeholder, `aria-label`, surrounding DOM text.
2. Normalize and score against a structured resume profile + alias map (e.g. `"first name"`, `"fname"`, `"given name"` → `personal.firstName`).
3. Scoring: exact match ≈ 0.98, contains ≈ 0.88, strong token overlap 0.55–0.85, plus small boosts for input-type compatibility and required fields.
4. Threshold (default **0.62**). Below that the field is left empty and logged — under-counting confidence is preferred to silent overclaiming.
5. One profile key is used at most once (prevents the same email landing in two fields).
6. **Site-specific overrides** exist only as a documented fallback when the generic scorer fails (Lever terse location labels, a few Workday/LinkedIn edge cases).

Every fill produces a log entry: detected field → matched key → confidence → value preview. Those logs roll up into the dashboard accuracy report.

### Platforms

| Platform | Approach |
|----------|----------|
| **Greenhouse** | Generic matcher is enough — no overrides |
| **Lever** | Small override map for terse location labels |
| **Workday** | `querySelectorAllDeep` pierces open shadow roots; closed shadows are logged as unmatched |
| **LinkedIn Easy Apply** | Modal + multi-step; MutationObserver re-detects new steps; extra `InputEvent` for React |

---

## Repo structure

```
autoapply/
├── extension/          # Chrome MV3 extension (load unpacked)
├── backend/            # FastAPI + SQLite
└── dashboard/          # Static accuracy + application tracker
```

---

## Quick start

### 1. Backend

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

PYTHONPATH=. python3 -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

API docs: http://127.0.0.1:8000/docs

Upload a resume:

```bash
curl -X POST http://127.0.0.1:8000/api/resumes/parse \
  -F "file=@/path/to/resume.pdf" \
  -F "label=Default" \
  -F "set_active=true"
```

### 2. Extension

1. Chrome → `chrome://extensions` → Developer mode
2. **Load unpacked** → select the `extension/` folder
3. Open a Greenhouse / Lever / Workday / LinkedIn Easy Apply form
4. Click the icon → **Autofill** → **Log as applied**
5. Optional: **Sync from backend** to use your parsed profile

### 3. Dashboard

```bash
cd dashboard
python3 -m http.server 5173
```

Open http://127.0.0.1:5173 — portfolio metric and per-platform accuracy update as you log applications.

---

## Portfolio metric

After logging real applications, the dashboard surfaces:

> **X% field-match accuracy across N applications · 4 platforms**

Backed by `GET /api/stats/accuracy`.

---

## Design constraints (non-negotiable)

- Local-first storage; cloud is opt-in
- No hardcoded CSS selectors as the primary matching strategy
- Every autofill action carries a confidence score
- Each phase ends in something demoable

---

## Stack

- **Extension:** TypeScript-oriented JS, Manifest V3, content scripts + service worker
- **Backend:** FastAPI, SQLAlchemy, SQLite (swap `DATABASE_URL` for Postgres/Supabase)
- **Parsing:** Offline heuristic extractor + plug-in point for Claude / Ollama
- **Dashboard:** Vanilla JS + CSS (no build step)

---

## License

MIT
