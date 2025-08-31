from fastapi import FastAPI
from app.routers import jobs, resume

app = FastAPI(title="AutoJob")

app.include_router(jobs.router, prefix="/jobs", tags=["jobs"])
app.include_router(resume.router, prefix="/resume", tags=["resume"])

@app.get("/")
def root():
    return {"message": "AutoJob API is running"}
