from fastapi import Depends, FastAPI
from sqlalchemy import text
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.modules.auth.router import router as auth_router


app = FastAPI(
    title="FinUp API",
    version="0.1.0",
)


app.include_router(auth_router)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
    }


@app.get("/health/database")
def database_health_check(
    db: Session = Depends(get_db),
):
    db.execute(text("SELECT 1"))

    return {
        "status": "ok",
        "database": "connected",
    }
