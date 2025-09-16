from fastapi import FastAPI
from .config import settings

app = FastAPI(title="Issue Tracker API", version="0.1.0")

@app.get("/healthz")
def healthz():
    return {"status": "ok"}
