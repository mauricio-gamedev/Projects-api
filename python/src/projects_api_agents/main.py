"""Minimal command-line agent using the OpenAI Agents SDK."""

import argparse
import asyncio

from agents import Agent, Runner

from .config import ensure_api_key_configured


def create_agent() -> Agent:
    return Agent(
        name="Projects API Assistant",
        instructions=(
            "You are the Projects API assistant. Answer the user's request clearly, "
            "accurately, and concisely. Do not claim to have performed actions you did not perform."
        ),
    )


async def run_prompt(prompt: str) -> str:
    ensure_api_key_configured()
    result = await Runner.run(create_agent(), prompt)
    return str(result.final_output)


def main() -> int:
    parser = argparse.ArgumentParser(description="Run the Projects API Python agent.")
    parser.add_argument("prompt", nargs="+", help="Prompt to send to the agent.")
    args = parser.parse_args()

    try:
        answer = asyncio.run(run_prompt(" ".join(args.prompt)))
    except (RuntimeError, ValueError) as error:
        parser.exit(status=1, message=f"Error: {error}\n")

    print(answer)
    return 0
