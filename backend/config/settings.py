from pydantic_settings import BaseSettings
from functools import lru_cache
from typing import Optional

class Settings(BaseSettings):
    # App
    APP_NAME: str = "SENTRA"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # PostgreSQL
    POSTGRES_USER: str
    POSTGRES_PASSWORD: str
    POSTGRES_DB: str
    POSTGRES_HOST: str = "localhost"
    POSTGRES_PORT: int = 5432

    # MongoDB
    MONGO_URI: str
    MONGO_DB: str = "sentra_unstructured"

    # Redis
    REDIS_URL: str = "redis://localhost:6379"

    # AI Engine
    OPENAI_API_KEY: Optional[str] = None
    HF_MODEL_NAME: str = "cardiffnlp/twitter-roberta-base-sentiment-latest"
    HF_EMOTION_MODEL: str = "j-hartmann/emotion-english-distilroberta-base"
    USE_OPENAI: bool = False

    # Typeform
    TYPEFORM_API_TOKEN: Optional[str] = None
    TYPEFORM_FORM_ID: Optional[str] = None
    TYPEFORM_WEBHOOK_SECRET: Optional[str] = None

    @property
    def DATABASE_URL(self) -> str:
        return (
            f"postgresql+asyncpg://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    @property
    def DATABASE_URL_SYNC(self) -> str:
        return (
            f"postgresql://{self.POSTGRES_USER}:"
            f"{self.POSTGRES_PASSWORD}@{self.POSTGRES_HOST}:"
            f"{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )

    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    return Settings()

settings = get_settings()
