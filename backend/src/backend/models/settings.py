from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    database_url: str = "postgresql+asyncpg://user:password@localhost/physical_ai"

    # Qdrant settings
    qdrant_url: Optional[str] = "http://localhost:6333"
    qdrant_api_key: Optional[str] = None

    # OpenAI settings
    openai_api_key: str = ""
    openai_model: str = "gpt-3.5-turbo"

    # Application settings
    app_name: str = "Physical AI & Humanoid Robotics API"
    debug: bool = False
    version: str = "1.0.0"

    # CORS settings
    frontend_url: str = "http://localhost:3000"

    class Config:
        env_file = ".env"


# Create a single instance of settings
settings = Settings()