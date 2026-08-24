import { expect, test } from "@playwright/test";

/**
 * The primary user journey (matches docs/1-requirements/1-3_scope-and-slices.md
 * demo script): log in, view the dashboard, filter and search, open a
 * ticket, change its status, add a note, create a new ticket, look up a
 * customer, log out.
 */
test("agent works a ticket from dashboard to resolution and creates a new one", async ({
  page,
}) => {
  await page.goto("/login");
  await page.locator("#email").fill("fiona.ross@scottishpower.example");
  await page.locator("#password").fill("agent1234");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page).toHaveURL(/\/dashboard$/);

  // Filter to open tickets, then search for a customer.
  await page.locator("#status-filter").selectOption("open");
  await expect(page.getByTestId("ticket-row").first()).toBeVisible();

  await page.locator("#status-filter").selectOption("");
  await page.locator("#ticket-search").fill("Wallace");
  await expect(page.getByTestId("ticket-row").first()).toContainText("Margaret Wallace");

  // Open the first matching ticket.
  await page.getByTestId("ticket-row").first().getByRole("link").click();
  await expect(page).toHaveURL(/\/tickets\/\d+$/);

  // Change status and add a note.
  await page.locator("#ticket-status").selectOption("in_progress");
  await expect(page.getByTestId("status-badge")).toContainText("In progress");

  const noteBody = `Playwright e2e note ${Date.now()}`;
  await page.locator("#note-body").fill(noteBody);
  await page.getByRole("button", { name: "Add note" }).click();
  await expect(page.getByTestId("note-history")).toContainText(noteBody);

  // Create a new ticket for an existing customer.
  await page.getByRole("link", { name: "New ticket" }).click();
  await expect(page).toHaveURL(/\/tickets\/new$/);

  await page.locator("#customer-search").fill("Margaret");
  await expect(page.getByTestId("customer-results")).toBeVisible();
  await page.getByTestId("customer-results").getByRole("button").first().click();

  await page.locator("#subject").fill("Playwright e2e ticket");
  await page.locator("#description").fill("Created by the automated end-to-end suite.");
  await page.locator("#category").selectOption("billing");
  await page.getByRole("button", { name: "Create ticket" }).click();

  await expect(page).toHaveURL(/\/tickets\/\d+$/);
  await expect(page.getByRole("heading", { name: /Playwright e2e ticket/ })).toBeVisible();

  // Customer lookup by account number.
  await page.getByRole("link", { name: "Customer lookup" }).click();
  await expect(page).toHaveURL(/\/customers$/);
  await page.locator("#customer-lookup-search").fill("SP-100234");
  await expect(page.getByTestId("customer-lookup-results")).toContainText("Margaret Wallace");

  // Log out returns to the login screen.
  await page.getByRole("button", { name: "Log out" }).click();
  await expect(page).toHaveURL(/\/login$/);
});
