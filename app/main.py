from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session 
from sqlalchemy import text

from .db import get_db

app = FastAPI(title="Issue Tracker API", version="0.1.0")

@app.get("/healthz")
def healthz(db: Session = Depends(get_db)):
    try:
        db.execute(text("SELECT 1"))
        return {"status": "ok"}
    except Exception as exc:
        raise HTTPException(status_code=500,
        detail={"status": "db_unreachable"})
