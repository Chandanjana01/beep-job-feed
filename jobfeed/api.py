"""HTTP API for the job feed. Run: uvicorn jobfeed.api:app --reload"""
from functools import lru_cache
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, Query

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

app = FastAPI(title="Job Feed API")


@lru_cache(maxsize=1)
def _jobs():
    return load(str(DATA_PATH))


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(None, description="e.g. Pune, Bangalore"),
    q: Optional[str] = Query(None, description="keyword in the job title, e.g. analyst"),
    fresher_only: bool = Query(True, description="only fresher-friendly jobs (default)"),
):
    results = search(_jobs(), city=city, role_contains=q, fresher_only=fresher_only)
    return {"count": len(results), "results": results}
