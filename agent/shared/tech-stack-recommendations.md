# Tech stack recommendations

Used in phase 2 when the requirement does not fix the stack. Present the recommendation, ask once, then proceed with the default if there is no answer. Record the final choice as `ADR-001` in `docs/DECISIONS.md`.

## Decision table

| Layer | Default (fastest to ship) | Good alternative | Pick the alternative when |
|---|---|---|---|
| Backend | Python 3.11 plus FastAPI plus SQLModel | .NET 8 Minimal API plus EF Core | The team is a .NET shop, or the requirement mentions enterprise Windows, strong typing at scale or existing .NET services |
| Frontend | React 18 plus Vite plus TypeScript plus Tailwind | Angular 17 plus Angular Material | The team already runs Angular, or the requirement mentions an existing Angular estate |
| Database | SQLite file for local | Postgres on Neon or Supabase free tier | More than one writer, deployment beyond a single instance, or real relational load |
| Vector store | ChromaDB local file | FAISS local, Pinecone or Azure AI Search hosted | Large corpus, multi user access or a managed service is required |
| LLM | Ollama local, `llama3.1:8b` or `qwen2.5:7b` | Azure OpenAI, OpenAI API, Anthropic API or Groq | Cloud quality, compliance approval or hosted deployment is needed |
| Orchestration | Plain SDK calls | LangChain, LlamaIndex, CrewAI or AutoGen | Multi step chains, tool use or multi agent flows are in the requirement |
| Auth | Simple JWT with local users | Auth0, Clerk or Entra ID | Real users, SSO or compliance |
| API docs | FastAPI auto OpenAPI | Swashbuckle for .NET | Stack dependent |
| Unit tests | pytest plus Vitest | xUnit for .NET | Stack dependent |
| E2E tests | Playwright (TypeScript) | Playwright (Python) | The team has no frontend TypeScript skills |
| Frontend hosting | Vercel | Netlify, Azure Static Web Apps | Existing cloud contract |
| Backend hosting | Vercel serverless functions | Render, Fly.io, Railway or Azure App Service | Long running jobs, websockets, background workers or a heavy container |
| CI | GitHub Actions | Azure DevOps | Existing DevOps estate |

## Defaults if nobody answers

```
Backend    : Python 3.11 + FastAPI + SQLModel
Database   : SQLite locally, Postgres (Neon free tier) for deployment
Frontend   : React 18 + Vite + TypeScript + Tailwind CSS
LLM        : Ollama local for development, provider swappable via one adapter
Tests      : pytest + Vitest + Playwright (minimal)
Hosting    : Vercel for frontend, Render for the API if serverless does not fit
CI         : GitHub Actions
```

## LLM adapter rule

If the project uses an LLM, wrap every call behind one interface, for example `app/services/llm_client.py`, exposing `complete(prompt, **opts)` and `embed(texts)`. Swapping Ollama for Azure OpenAI must be a config change, not a code change.

```
LLM_PROVIDER=ollama            # ollama | openai | azure | anthropic
LLM_MODEL=llama3.1:8b
LLM_BASE_URL=http://localhost:11434
LLM_API_KEY=
```

## Non functional defaults

- API response target under 500 ms for simple reads.
- Pagination on any list endpoint that can return more than 50 rows.
- Structured JSON logs, request ID on every log line.
- Health endpoint at `/api/v1/health`.
- CORS restricted to the known frontend origin, never `*` in a deployed environment.
