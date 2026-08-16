"""
AutoApply Backend — Phase 6

FastAPI + SQLite (swap DATABASE_URL for Supabase/Postgres later).

Endpoints:
  GET  /api/health
  GET  /api/variants
  GET  /api/variants/active
  POST /api/variants/suggest
  POST /api/resumes/parse
  GET  /api/applications
  POST /api/applications
  GET  /api/stats/accuracy
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import init_db
from app.routers import profiles, applications, stats

app = FastAPI(
    title="AutoApply Backend",
    description="Resume variants, parsing, application tracking, accuracy metrics",
    version="0.6.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(profiles.router)
app.include_router(applications.router)
app.include_router(stats.router)


@app.on_event("startup")
def on_startup():
    init_db()
    print("[AutoApply] Backend started — Phase 6 (accuracy + variant suggest)")


@app.get("/")
def root():
    return {
        "service": "AutoApply Backend",
        "phase": 6,
        "docs": "/docs",
        "health": "/api/health",
        "accuracy": "/api/stats/accuracy",
    }
