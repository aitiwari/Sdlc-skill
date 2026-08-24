import { expect, test } from "@playwright/test";

test.describe("03 validation", () => {
  test("an invalid login shows an error and does not navigate away", async ({ page }) => {
    await page.goto("/login");
    await page.locator("#email").fill("fiona.ross@scottishpower.example");
    await page.locator("#password").fill("wrong-password");
    await page.getByRole("button", { name: "Sign in" }).click();

    await expect(page.getByTestId("error-banner")).toBeVisible();
    await expect(page).toHaveURL(/\/login$/);
  });

  test("submitting an empty note is blocked with a validation message", async ({ page }) => {
    await page.goto("/login");
    await page.locator("#email").fill("fiona.ross@scottishpower.example");
    await page.locator("#password").fill("agent1234");
    await page.getByRole("button", { name: "Sign in" }).click();
    await expect(page).toHaveURL(/\/dashboard$/);

    // Search for a specific seeded ticket known to already carry a note,
    // rather than relying on dashboard ordering -- ordering can shift
    // depending on what earlier specs in this run have touched.
    await page.locator("#ticket-search").fill("Wallace");
    await page
      .getByTestId("ticket-row")
      .filter({ hasText: "Meter reading dispute" })
      .getByRole("link")
      .click();
    await expect(page).toHaveURL(/\/tickets\/\d+$/);

    // This ticket is seeded with a note, so the history list (not the
    // empty state) must already be present.
    await expect(page.getByTestId("note-history")).toBeVisible();
    const notesBefore = await page.getByTestId("note-history").locator("li").count();
    expect(notesBefore).toBeGreaterThan(0);

    await page.getByRole("button", { name: "Add note" }).click();
    await expect(page.getByRole("alert").filter({ hasText: "Note cannot be empty." })).toBeVisible();

    const notesAfter = await page.getByTestId("note-history").locator("li").count();
    expect(notesAfter).toBe(notesBefore);
  });
});
