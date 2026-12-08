"""ainv: TRIZ contradiction analysis with pydantic-ai and a local Ollama model."""
import os

# Hide pydantic-ai's startup banner (set PYDANTIC_AI_NO_BANNER=0 to see it again).
os.environ.setdefault('PYDANTIC_AI_NO_BANNER', '1')
