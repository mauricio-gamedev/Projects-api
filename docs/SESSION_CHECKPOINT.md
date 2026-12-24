# Session checkpoint

## Repository
- Repository: `mauricio-gamedev/Projects-api`
- Default branch: `main`
- Initial inspection on 2026-12-24 found the repository empty.

## Objective
Establish a minimal dual-language starting point for the official OpenAI Agents SDK:
- Python using `openai-agents`.
- TypeScript using `@openai/agents` and Zod v4.

## Security boundary
The user's API key is not available to this repository integration and must not be requested in chat or committed. Both examples must read `OPENAI_API_KEY` from the process environment. A local key is configured by the user outside Git.

## Current status
- Repository instructions added in `AGENTS.md`.
- Initial dual-SDK scaffold is pending on a feature branch.
- No agent behavior beyond a basic example should be introduced without a concrete requirement.
