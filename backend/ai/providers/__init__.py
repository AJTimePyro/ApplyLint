from core.config import settings

if settings.LLM_PROVIDER == "ollama":
    from ai.providers.ollama import llm
else:
    from ai.providers.openai_compatible import llm

__all__ = ["llm"]
