---
name: scp-phase10-vercel-deploy
description: Phase 10 of the SCP pipeline. Deploys the frontend to Vercel, deploys or configures the backend, sets environment variables, runs a post deployment smoke test and writes the deployment document. Use this skill when the user says /scp-phase10-vercel-deploy, asks to deploy the project, put it live or configure hosting, or when phase 9 is done and phase 10 is not.
---

# Phase 10: Vercel deployment

## Preconditions

- Phase 9 ✅ DONE, code pushed to GitHub with CI green.
- A Vercel account, and a database that is reachable from the internet if the app stores data.

## Steps

1. **Pick the deployment shape** and record it as an ADR:
   - **A**: Frontend on Vercel, backend as Vercel serverless functions. Simplest, works when requests are short and stateless.
   - **B**: Frontend on Vercel, backend on Render, Fly.io or Railway. Use when the API needs a long running process, background jobs, websockets or a heavy container.
   - **C**: Full stack framework on Vercel if the design chose Next.js.

2. **Move the database off SQLite** if the app writes data. A Vercel or Render filesystem is not durable. Create a free Postgres on Neon or Supabase, point the connection string at it, run the migration and the seed script, and confirm locally against the hosted database first.

3. **Prepare the frontend build.** Set the Vercel project root to `src/frontend`, build command `npm run build`, output directory `dist`. Add `VITE_API_BASE_URL` pointing at the deployed API.

4. **Deploy.**
   ```bash
   npx vercel --cwd src/frontend            # preview
   npx vercel --cwd src/frontend --prod     # production
   ```
   Or connect the GitHub repository in the Vercel dashboard so every push deploys automatically.

5. **Set environment variables** in the hosting dashboards for both halves, matching `.env.example`. Never commit real values. Record the variable names, not the values, in the deployment document.

6. **Fix CORS and URLs.** The backend must allow the exact Vercel domain, not `*`. The frontend must call the deployed API, not localhost.

7. **Run the post deployment smoke test.** Point Playwright at the live URL and run the smoke spec:
   ```bash
   PLAYWRIGHT_BASE_URL=https://<project>.vercel.app npx playwright test 01-smoke.spec.ts
   ```
   Also check the health endpoint and the main flow by hand.

8. **Write `docs/10-deployment/10-1_deployment.md`**: the architecture chosen, both URLs, the environment variable list, the build settings, the deploy and rollback commands, the smoke test result and the cost note for the free tiers.

9. **Close the project.** Mark phase 10 ✅ DONE, add the live URL to the README and `PROJECT_STATUS.md`, and write the final change log line.

## Outputs

```
docs/10-deployment/10-1_deployment.md
vercel.json (if custom routing or functions are needed)
README.md, docs/PROJECT_STATUS.md   (live URLs added)
```

## Quality gate

- The live frontend loads and the main journey works against the deployed API.
- The health endpoint returns 200 in production.
- No secret is in the repository, all secrets are in the platform settings.
- The smoke spec passes against the live URL.
- Rollback steps are written down.

## Handover

Give the live URL, the API URL, the smoke test result and the full phase board showing all ten phases ✅ DONE.
