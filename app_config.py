from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    CREWAI_API_KEY: str | None = None
    CREW_MODEL: str = "gpt-4o-mini"
    DB_URL: str = "sqlite:///./app.db"
    REDIS_URL: str = "redis://localhost:6379/0"
    TEMPERATURE: float = 0.0
    MAX_TOKENS: int = 2000

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()
