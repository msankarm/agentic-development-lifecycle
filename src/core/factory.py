from __future__ import annotations

import os
from dataclasses import dataclass
from typing import Literal

from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI


Provider = Literal["anthropic", "openai", "google"]


@dataclass(frozen=True)
class LLMConfig:
    temperature: float = 0.0


class LLMFactory:
    """Universal strategy for model swapping.

    Keep provider selection as configuration so the architecture isn't coupled
    to any single LLM vendor.
    """

    @staticmethod
    def get_model(provider: Provider = "anthropic", config: LLMConfig | None = None):
        cfg = config or LLMConfig()

        if provider == "anthropic":
            api_key = os.getenv("ANTHROPIC_API_KEY", "")
            if not api_key:
                raise RuntimeError("ANTHROPIC_API_KEY is missing")
            return ChatAnthropic(model="claude-3-7-sonnet-latest", temperature=cfg.temperature)

        if provider == "openai":
            api_key = os.getenv("OPENAI_API_KEY", "")
            if not api_key:
                raise RuntimeError("OPENAI_API_KEY is missing")
            return ChatOpenAI(model="gpt-4o", temperature=cfg.temperature)

        if provider == "google":
            api_key = os.getenv("GOOGLE_API_KEY", "")
            if not api_key:
                raise RuntimeError("GOOGLE_API_KEY is missing")
            return ChatGoogleGenerativeAI(model="gemini-1.5-pro", temperature=cfg.temperature)

        raise ValueError(f"Provider {provider} not supported.")
