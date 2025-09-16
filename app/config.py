from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Issue Tracker API"
    JWT_SECRET: str = "dev-secret"
    DATABASE_URL: str = "sqlite:///./dev.db"

    model_config = SettingsConfigDict(env_file=".env", env_prefix="", case_sensitive=False)

settings = Settings()