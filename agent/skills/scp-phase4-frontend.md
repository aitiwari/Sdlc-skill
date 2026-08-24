---
name: scp-phase4-frontend
description: Phase 4 of the SCP pipeline. Builds the frontend from the phase 2 design against the live backend, with a modular feature structure, a typed API client, real screens for the Slice 1 stories and component unit tests. Use this skill when the user says /scp-phase4-frontend, asks to build the UI, React app or screens, or when phase 3 is done and phase 4 is not.
---

# Phase 4: Frontend coding

## Preconditions

- Phase 3 ✅ DONE, backend runs and its endpoints respond.

## Inputs

- `docs/2-design/2-1_design-document.md` (route map, screens, component hierarchy)
- `docs/3-backend/3-1_backend-notes.md` (real endpoint list)
- `docs/BACKLOG.md` frontend tasks
- `agent/shared/developer-guidelines.md`

## Steps

1. **Scaffold locally.**
   ```bash
   cd src/frontend
   npm create vite@latest . -- --template react-ts
   npm install
   npm install -D tailwindcss postcss autoprefixer vitest @testing-library/react @testing-library/jest-dom jsdom
   npx tailwindcss init -p
   ```
   No global installs. `npx` is fine for one off commands.

2. **Create the structure** from the guidelines: `app/`, `pages/`, `components/`, `features/`, `lib/`, `types/`.

3. **Build the API client first** in `src/lib/api.ts`: one typed function per endpoint, base URL from `import.meta.env.VITE_API_BASE_URL`, one error shape handled in one place. Never call `fetch` directly from a component.

4. **Build screens in Slice 1 order.** For each screen: types, api calls, feature hook, then the component. Every screen handles four states: loading, empty, error and populated. A screen without an error state is not done.

5. **Keep it clean and simple.** Tailwind utility classes, one layout component, consistent spacing, sensible page titles. No component library unless the design chose one.

6. **Add unit tests** with Vitest next to the components. Cover one render test per screen and one interaction test for the main form.
   ```bash
   cd src/frontend && npm run test
   ```

7. **Wire the environment.** `src/frontend/.env.example` with `VITE_API_BASE_URL=http://localhost:8000`. Confirm CORS on the backend allows the dev origin.

8. **Update tasks in `docs/BACKLOG.md` as you finish each one**, and write `docs/4-frontend/4-1_frontend-notes.md` with the run command, the screen list, the state approach and any deviation from the design.

## Outputs

```
src/frontend/**                    working UI with tests
src/frontend/.env.example
docs/4-frontend/4-1_frontend-notes.md
docs/BACKLOG.md, docs/PROJECT_STATUS.md   (updated)
```

## Quality gate

- `npm run dev` starts and the main flow works end to end against the running backend.
- Every Slice 1 story has a usable screen.
- Loading, empty and error states exist on every data driven screen.
- No hardcoded URLs, no `console.log` left in the code.
- `npm run build` succeeds.

## Handover

Show the run commands for both halves, the screen list, the build and test results, then point to `/scp-phase5-code-review`.
