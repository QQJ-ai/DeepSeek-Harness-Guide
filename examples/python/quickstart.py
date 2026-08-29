"""Minimal OpenAI-compatible API connection test.

Create a .env file from .env.example before running this script.
"""

from __future__ import annotations

import os
import sys

from dotenv import load_dotenv
from openai import APIConnectionError, APIStatusError, OpenAI


def required_env(name: str) -> str:
    value = os.getenv(name, "").strip()
    if not value or value.startswith("your-") or value == "your_api_key_here":
        raise SystemExit(
            f"Missing {name}. Copy .env.example to .env and fill in the value."
        )
    return value


def main() -> None:
    load_dotenv()

    client = OpenAI(
        api_key=required_env("RELAYROUTER_API_KEY"),
        base_url=required_env("RELAYROUTER_BASE_URL"),
    )
    model = required_env("RELAYROUTER_MODEL")
    prompt = " ".join(sys.argv[1:]).strip() or "请用三句话介绍 DeepSeek Harness。"

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            timeout=60,
        )
    except APIConnectionError as exc:
        raise SystemExit(f"Connection failed: check your Base URL and network. {exc}")
    except APIStatusError as exc:
        raise SystemExit(
            f"API request failed with status {exc.status_code}. "
            "Check the API key, model ID, quota, and Base URL."
        )

    print(response.choices[0].message.content or "[Empty response]")


if __name__ == "__main__":
    main()
