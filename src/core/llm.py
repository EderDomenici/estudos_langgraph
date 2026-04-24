from langchain_openai import ChatOpenAI
from src.core.config import settings

def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=settings.OPENROUTER_API_KEY,
        model=settings.MODEL_NAME,
        temperature=0
    )