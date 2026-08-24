import { expect, test } from "@playwright/test";

test.describe("01 smoke", () => {
  test("the app loads and the login screen renders", async ({ page }) => {
    await page.goto("/");
    await expect(page).toHaveURL(/\/login$/);
    await expect(page.getByRole("heading", { name: "Scottish Power Support" })).toBeVisible();
    await expect(page.locator("#email")).toBeVisible();
    await expect(page.locator("#password")).toBeVisible();
    await expect(page.getByRole("button", { name: "Sign in" })).toBeVisible();
  });

  test("logging in renders the dashboard main screen", async ({ page }) => {
    await page.goto("/login");
    await page.locator("#email").fill("fiona.ross@scottishpower.example");
    await page.locator("#password").fill("agent1234");
    await page.getByRole("button", { name: "Sign in" }).click();

    await expect(page).toHaveURL(/\/dashboard$/);
    await expect(page.getByRole("heading", { name: "Ticket dashboard" })).toBeVisible();
    await expect(page.getByTestId("status-summary")).toBeVisible();
  });
});
