from langchain_openai import ChatOpenAI

from core.config import settings

llm = ChatOpenAI(
    model=settings.LLM_MODEL,
    api_key=settings.LLM_API_KEY or "not-needed",
    base_url=settings.LLM_BASE_URL,
    temperature=0,
)
