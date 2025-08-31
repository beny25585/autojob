from fastapi import APIRouter
import json, asyncio
from app.services import ingest

router = APIRouter()

@router.get("/refresh")
async def refresh_jobs():
    with open("app/sources.json") as f:
        sources = json.load(f)

    jobs = []

    # Greenhouse
    for company in sources["greenhouse"]:
        jobs += await ingest.fetch_greenhouse(company)

    # Lever
    for company in sources["lever"]:
        jobs += await ingest.fetch_lever(company)

    # Workday
    for entry in sources["workday"]:
        jobs += await ingest.fetch_workday(entry["url"])

    return {"jobs_found": len(jobs), "jobs": jobs}
