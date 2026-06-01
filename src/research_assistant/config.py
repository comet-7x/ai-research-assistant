import os

from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

BASE_URL: str | None = os.getenv("RESEARCH_BASE_URL")
API_KEY: str = os.getenv("RESEARCH_API_KEY", os.getenv("OPENAI_API_KEY", ""))
MODEL: str = os.getenv("RESEARCH_MODEL", "gpt-4o")


def get_openai_client() -> AsyncOpenAI:
    kwargs: dict = {"api_key": API_KEY}
    if BASE_URL:
        kwargs["base_url"] = BASE_URL
    return AsyncOpenAI(**kwargs)
