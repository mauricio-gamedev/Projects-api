"""Environment configuration helpers."""

import os


def ensure_api_key_configured(api_key: str | None = None) -> None:
    """Fail early when the OpenAI API key is not configured.

    The key is checked only for presence and is never returned or logged.
    """
    configured_key = api_key if api_key is not None else os.environ.get("OPENAI_API_KEY")
    if not configured_key or not configured_key.strip():
        raise RuntimeError(
            "OPENAI_API_KEY is not set. Configure it in the environment before running the agent."
        )
