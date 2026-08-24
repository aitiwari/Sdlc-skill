import { defineConfig, devices } from "@playwright/test";
import path from "node:path";

/**
 * Minimal e2e suite for the Scottish Power Customer Support Dashboard.
 * Starts both the backend (FastAPI) and frontend (Vite) dev servers
 * against a throwaway SQLite database seeded on startup, then runs three
 * to five specs against the real running app -- no mocking.
 */

const FRONTEND_PORT = 5183;
const BACKEND_PORT = 8010;
const BASE_URL = `http://127.0.0.1:${FRONTEND_PORT}`;

const repoRoot = path.resolve(__dirname, "../..");
const backendDir = path.join(repoRoot, "src/backend");
const frontendDir = path.join(repoRoot, "src/frontend");

export default defineConfig({
  testDir: __dirname,
  testMatch: "*.spec.ts",
  timeout: 30_000,
  fullyParallel: false,
  workers: 1,
  retries: 0,
  reporter: [["list"]],
  use: {
    baseURL: process.env.E2E_BASE_URL ?? BASE_URL,
    trace: "retain-on-failure",
    screenshot: "only-on-failure",
  },
  projects: [
    {
      name: "chromium",
      use: {
        ...devices["Desktop Chrome"],
        launchOptions: {
          executablePath: "/opt/pw-browsers/chromium",
          args: ["--no-sandbox"],
        },
      },
    },
  ],
  webServer: [
    {
      command:
        `rm -f e2e-test.db && ` +
        `.venv/bin/uvicorn app.main:app --host 127.0.0.1 --port ${BACKEND_PORT}`,
      cwd: backendDir,
      url: `http://127.0.0.1:${BACKEND_PORT}/api/v1/health`,
      timeout: 30_000,
      reuseExistingServer: false,
      env: {
        DATABASE_URL: "sqlite:///./e2e-test.db",
        JWT_SECRET: "e2e-test-secret",
        CORS_ORIGINS: `http://127.0.0.1:${FRONTEND_PORT}`,
        SEED_ON_STARTUP: "true",
      },
    },
    {
      command: `npm run dev -- --host 127.0.0.1 --port ${FRONTEND_PORT}`,
      cwd: frontendDir,
      url: BASE_URL,
      timeout: 30_000,
      reuseExistingServer: false,
      env: {
        VITE_API_BASE_URL: `http://127.0.0.1:${BACKEND_PORT}`,
      },
    },
  ],
});
