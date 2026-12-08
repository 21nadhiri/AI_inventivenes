from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

PROJECT_ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    """Typed configuration loaded from .env at the project root."""
    model_config = SettingsConfigDict(env_file=PROJECT_ROOT / '.env', extra='ignore')

    ollama_base_url: str = 'http://localhost:11434/v1'
    ollama_api_key: str = 'ollama'
    openrouter_api_key: str = ''
    local_model: str = 'qwen3:14b'


settings = Settings()
