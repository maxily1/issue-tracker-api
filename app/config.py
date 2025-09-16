from pydantic import BaseModel
import os

class Settings(BaseModel):
    APP_NAME: str = "Issue Tracker API"
    JWT_SECRET: str = os.getenv("JWT_SECRET", "dev-secret")
    DATABASE_URL: str = os.getenv("DATABASE_URL", "sqlite:///./dev.db")

settings = Settings()
