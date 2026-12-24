# Projects API

Starter repository for the official **OpenAI Agents SDK** in Python and TypeScript.

Both implementations are intentionally small and independent. They demonstrate the same first step: read `OPENAI_API_KEY` from the process environment, create one agent, run a user prompt, and print the final response.

## Requirements

- Python 3.10 or newer.
- Node.js 22 or newer.
- An OpenAI API key with API billing enabled.

## Configure the API key

Set the key in the terminal session where you will run an example. Do not paste it into source code or commit it to Git.

**Linux, macOS, and Termux:**

```bash
export OPENAI_API_KEY="your-key"
```

**Windows PowerShell:**

```powershell
$env:OPENAI_API_KEY = "your-key"
```

The examples read this environment variable automatically through the OpenAI SDK configuration. They do not print or persist it.

## Python

From the repository root:

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
# Linux, macOS, and Termux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install the package and development dependencies:

```bash
python -m pip install -e "./python[dev]"
```

Run the example:

```bash
python -m projects_api_agents "Explain what an AI agent is."
```

Run Python tests:

```bash
python -m pytest python/tests -q
```

## TypeScript

From the repository root:

```bash
cd typescript
npm install
npm run dev -- "Explain what an AI agent is."
```

Run TypeScript tests and type checking:

```bash
npm test
npm run typecheck
```

## Project layout

```text
.
├── .github/workflows/ci.yml
├── docs/SESSION_CHECKPOINT.md
├── python/
│   ├── pyproject.toml
│   ├── src/projects_api_agents/
│   └── tests/
└── typescript/
    ├── package.json
    └── src/
```

## Security notes

- Never commit a populated `.env` file, API key, or other credential.
- Configure `OPENAI_API_KEY` in your local environment or deployment secret manager.
- Add `OPENAI_API_KEY` as a GitHub Actions or deployment secret only when a workflow or deployment actually needs to make authenticated API requests.
- The CI tests here are local/unit checks and do not call the OpenAI API or require a secret.

## Official references

- [Agents SDK quickstart](https://developers.openai.com/api/docs/guides/agents/quickstart)
- [Python Agents SDK](https://openai.github.io/openai-agents-python/)
- [TypeScript Agents SDK](https://openai.github.io/openai-agents-js/)
