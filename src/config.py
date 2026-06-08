"""Application configuration loaded from environment variables.

Validation is fail-fast: if a required variable is missing, the process
raises immediately at startup instead of failing deep inside a request.
"""
from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()

_REQUIRED = ("OPENAI_API_KEY",)


@dataclass(frozen=True)
class Settings:
    openai_api_key: str
    model_name: str
    approval_threshold: float


def load_settings() -> Settings:
    missing = [key for key in _REQUIRED if not os.getenv(key)]
    if missing:
        raise RuntimeError(
            "Missing required environment variables: " + ", ".join(missing)
        )
    return Settings(
        openai_api_key=os.environ["OPENAI_API_KEY"],
        model_name=os.getenv("LLM_MODEL", "gpt-4o-mini"),
        approval_threshold=float(os.getenv("AUTO_APPROVE_THRESHOLD", "5000")),
    )
