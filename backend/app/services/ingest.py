import httpx, json
from typing import List, Dict

def filter_job(job: Dict) -> bool:
    title = job.get("title", "").lower()
    location = job.get("location", "").lower()
    if "israel" not in location:
        return False
    if "electrical" in title or "vlsi" in title or "fpga" in title:
        if "high voltage" not in title:
            return True
    return False

async def fetch_greenhouse(company: str) -> List[Dict]:
    url = f"https://boards.greenhouse.io/{company}.json"
    async with httpx.AsyncClient() as client:
        r = await client.get(url)
        data = r.json()
        return [job for job in data.get("jobs", []) if filter_job(job)]

async def fetch_lever(company: str) -> List[Dict]:
    url = f"https://jobs.lever.co/{company}.json"
    async with httpx.AsyncClient() as client:
        r = await client.get(url)
        data = r.json()
        return [job for job in data if filter_job(job)]

async def fetch_workday(url: str) -> List[Dict]:
    async with httpx.AsyncClient() as client:
        r = await client.get(url)
        data = r.json()
        jobs = data.get("jobPostings", [])
        return [job for job in jobs if filter_job(job)]
