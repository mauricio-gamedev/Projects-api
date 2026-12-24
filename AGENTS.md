# Repository instructions

## Purpose
This repository contains small, maintainable examples and services built with the official OpenAI Agents SDK for Python and TypeScript.

## Security
- Never commit API keys, tokens, credentials, or populated `.env` files.
- Read the OpenAI credential only from the `OPENAI_API_KEY` environment variable.
- Do not print, log, serialize, or return the API key.
- Keep secrets out of source files, tests, documentation, issues, and pull-request descriptions.

## Implementation
- Keep the Python and TypeScript examples behaviorally aligned where practical.
- Prefer the official SDK packages: `openai-agents` for Python and `@openai/agents` for TypeScript.
- Keep examples minimal until a concrete product requirement calls for more architecture.
- Do not pin a model unless the project requirement explicitly selects one.

## Verification
- Run the focused tests for the language being changed.
- Run the full repository CI checks before merging.
- Do not claim tests passed unless the commands or CI actually ran successfully.
