import os

from agents import ModelSettings, OpenAIChatCompletionsModel, set_tracing_disabled
from dotenv import load_dotenv
from openai import AsyncOpenAI

load_dotenv()

BASE_URL: str | None = os.getenv("RESEARCH_BASE_URL", "http://steins-middleware.steins.net:9912/v1")
API_KEY: str = os.getenv("RESEARCH_API_KEY", "EMPTY")
MODEL_NAME: str = os.getenv("RESEARCH_MODEL", "Qwen/Qwen3.5-27B")

set_tracing_disabled(disabled=True)

_client = AsyncOpenAI(base_url=BASE_URL, api_key=API_KEY)

# Qwen3 系列需要关闭 thinking 模式才能正常使用 function calling
_QWEN3_EXTRA_BODY = {"chat_template_kwargs": {"enable_thinking": False}}


def get_model() -> OpenAIChatCompletionsModel:
    """Return a configured OpenAIChatCompletionsModel instance."""
    return OpenAIChatCompletionsModel(model=MODEL_NAME, openai_client=_client)


def get_model_settings() -> ModelSettings | None:
    """Return extra ModelSettings required by the current model, or None."""
    if "qwen3" in MODEL_NAME.lower() or MODEL_NAME == "Qwen/Qwen3.5-27B":
        return ModelSettings(extra_body=_QWEN3_EXTRA_BODY)
    return None
