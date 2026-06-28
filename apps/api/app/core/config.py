from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    # App
    app_name: str = "ContentOS API"
    version: str = "0.1.0"
    environment: str = "development"
    secret_key: str = "change_this_in_production"
    debug: bool = True

    # Database
    database_url: str = "postgresql+asyncpg://contentos:contentos_dev@localhost:5432/contentos"

    # Redis
    redis_url: str = "redis://localhost:6379/0"

    # Supabase
    supabase_url: str = ""
    supabase_anon_key: str = ""
    supabase_service_key: str = ""

    # AI Providers — order = fallback priority
    gemini_api_key: str = ""
    openai_api_key: str = ""

    # Default AI config
    default_ai_provider: str = "gemini"   # gemini | openai | ollama
    default_ai_model: str = "gemini-1.5-flash"

    # Storage
    cloudinary_cloud_name: str = ""
    cloudinary_api_key: str = ""
    cloudinary_api_secret: str = ""

    # Voice
    elevenlabs_api_key: str = ""

    # Stock footage
    pexels_api_key: str = ""
    pixabay_api_key: str = ""

    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    return Settings()


settings = get_settings()
