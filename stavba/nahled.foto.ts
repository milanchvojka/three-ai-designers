import { expect, test } from "@playwright/test";
import { resolve } from "node:path";

for (const jazyk of ["cs", "en"])
  test(`náhled ${jazyk}`, async ({ page }) => {
    await page.emulateMedia({ reducedMotion: "reduce" });
    await page.goto(`file://${resolve(__dirname, "nahled.html")}#${jazyk}`);
    await page.waitForLoadState("networkidle");
    await page.evaluate(() => document.fonts.ready);
    expect(await page.evaluate(() => [...document.images].every((i) => i.naturalWidth > 0))).toBe(true);
    await page.waitForTimeout(300);
    await page.screenshot({ path: resolve(__dirname, `../docs/img/nahled-${jazyk}.jpg`), type: "jpeg", quality: 88 });
  });
