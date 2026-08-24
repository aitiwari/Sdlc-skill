# Developer guidelines

Read this before writing any code in phase 3, 4, 5, 6 or 8.

## 1. Environment rules

**Python**

```bash
cd src/backend
python -m venv .venv                 # project local, never global
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

- `.venv/` is always in `.gitignore`.
- Pin versions in `requirements.txt`. Keep dev only packages in `requirements-dev.txt`.
- Never run `pip install` without the virtual environment active. Never use `sudo pip`.

**Node**

```bash
cd src/frontend
npm install                          # local node_modules only
```

- No `npm install -g` anywhere in the workflow. Use `npx` for one off tools.
- Commit the lock file.

**.NET**

```bash
cd src/backend
dotnet new webapi -o Api
dotnet restore
```

- Use local tool manifests (`dotnet new tool-manifest`, `dotnet tool install --local`).

## 2. Project structure

Backend (FastAPI example, mirror the same idea in .NET):

```
src/backend/
├── app/
│   ├── main.py            app wiring only, no business logic
│   ├── core/              config, logging, security helpers
│   ├── models/            ORM models
│   ├── schemas/           request and response models
│   ├── routers/           one file per resource
│   ├── services/          business logic, framework free
│   └── db/                session, migrations, seed
├── tests/                 unit tests, mirrors app/ structure
├── requirements.txt
└── .env.example
```

Frontend (React plus Vite):

```
src/frontend/src/
├── main.tsx
├── app/                   routing, providers, layout
├── pages/                 one folder per screen
├── components/            reusable presentational components
├── features/              feature slices, each with its own hooks and api calls
├── lib/                   api client, formatters, helpers
└── types/                 shared TypeScript types
```

## 3. Coding standards

- One responsibility per file. If a file passes roughly 300 lines, split it.
- Functions stay short and named for what they do, not how they do it.
- Business logic lives in services, never inside route handlers or React components.
- Type everything. Python type hints plus Pydantic, TypeScript strict mode on the frontend.
- Configuration comes from environment variables through one config module. No hardcoded URLs, keys or connection strings.
- Errors are handled where they can be answered. Return clear API error shapes: `{ "error": { "code": "...", "message": "..." } }`.
- Log with a structured logger, never `print` or `console.log` in committed code.
- Comments explain why, not what. Public functions get a one line docstring.
- No dead code, no commented out blocks, no TODO without a `TASK-nnn` reference.

## 4. API rules

- REST paths are plural nouns: `/api/patients`, `/api/patients/{id}/vitals`.
- Use correct status codes: 200, 201, 400, 401, 403, 404, 409, 422, 500.
- Validate every input at the boundary. Never trust the client.
- Version the API from day one: `/api/v1/...`.
- Keep an OpenAPI schema. FastAPI gives it for free at `/docs`.

## 5. Database rules

- Start with SQLite for local development unless the requirement says otherwise.
- Access the database only through the data layer. No raw SQL scattered in routers.
- Always use parameterised queries or the ORM. String concatenation into SQL is banned.
- Include a `seed` script so a fresh clone has demo data in one command.

## 6. Git rules

- Conventional commits: `feat:`, `fix:`, `docs:`, `test:`, `chore:`, `refactor:`.
- One commit per completed subtask, message references the task ID, for example `feat(patients): add create endpoint (TASK-012)`.
- Branch naming: `feature/TASK-012-create-patient`.
- `.gitignore` covers `.venv/`, `node_modules/`, `.env`, `*.db`, `dist/`, `__pycache__/`, `.pytest_cache/`, `playwright-report/`.

## 7. Definition of done for a coding subtask

1. Code written and following the structure above.
2. Unit test added for the happy path and one edge case.
3. Runs locally with a documented command.
4. `docs/BACKLOG.md` row updated to ✅ DONE with the file paths touched.
5. No secrets, no debug prints, no unused imports.
