from pydantic_ai.models.ollama import OllamaModel
from pydantic_ai.providers.ollama import OllamaProvider

from ainv.settings import settings


def local_model(name: str | None = None) -> OllamaModel:
    """A model served by the local Ollama instance."""
    return OllamaModel(
        name or settings.local_model,
        provider=OllamaProvider(base_url=settings.ollama_base_url),
    )
