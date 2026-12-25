import { expect, test } from "@playwright/test";
import { resolve } from "node:path";

// Snímky všech stránek v obou jazycích a šířkách + kontrola, že stránka nepřetéká do šířky a že přepínač jazyka vede na
// tutéž stránku a zpět. Snímky: snimky/.
const WEB = resolve(__dirname, "../docs/") + "/";
const OUT = resolve(__dirname, "../snimky/") + "/"; // není v gitu
const STRANKY = ["index", "proces", "navrhy", "hodnoceni", "vysledek", "prilohy/index", "prilohy/ux-researcher", "prilohy/visual-designer", "prilohy/ukol-rady"];
test.use({ deviceScaleFactor: 1 });

for (const jazyk of ["", "en/"])
  for (const sirka of [1280, 820, 390])
    test(`${jazyk || "cs/"} ${sirka}`, async ({ page }) => {
      const chyby: string[] = [];
      page.on("pageerror", (e) => chyby.push(e.message));
      await page.emulateMedia({ reducedMotion: "reduce" });
      await page.setViewportSize({ width: sirka, height: 1600 });
      for (const s of STRANKY) {
        await page.goto(`file://${WEB}${jazyk}${s}.html`);
        await page.evaluate(() => document.querySelectorAll("img").forEach((i) => (i.loading = "eager")));
        await page.waitForLoadState("networkidle");
        const pretece = await page.evaluate(() => {
          const w = document.documentElement.clientWidth;
          return [...document.querySelectorAll("main *, footer *, .nav *")]
            .filter((e) => e.getBoundingClientRect().right > w + 1 && !e.closest(".table-wrap, .frame-nav, .nav-links ol, svg, canvas"))
            .map((e) => `${e.tagName}.${e.className}`).slice(0, 5);
        });
        expect.soft(pretece, `${jazyk}${s} ${sirka}`).toEqual([]);
        const h = await page.evaluate(() => document.documentElement.scrollHeight);
        const jmeno = `${jazyk ? "en" : "cs"}-${sirka}-${s.replace("/", "-")}`;
        for (let y = 0, n = 1; y < Math.min(h, 9600); y += 1500, n++) {
          await page.evaluate((v) => scrollTo({ top: v, behavior: "instant" }), y);
          await page.waitForTimeout(60);
          await page.screenshot({ path: `${OUT}${jmeno}-${n}.png` });
        }
      }
      expect(chyby).toEqual([]);
    });

test("přepínač jazyka drží stránku i oddíl, zvětšení mluví jazykem stránky", async ({ page }) => {
  await page.goto(`file://${WEB}hodnoceni.html#h-ceka`);
  await page.locator("[data-jazyk]").click();
  await expect(page).toHaveURL(/docs\/en\/hodnoceni\.html#h-ceka$/);
  await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await page.locator("[data-jazyk]").click();
  await expect(page).toHaveURL(/docs\/hodnoceni\.html#h-ceka$/);
  await page.goto(`file://${WEB}en/navrhy.html`);
  await page.locator("a[data-lb]").first().click();
  await expect(page.getByRole("button", { name: "Next" })).toBeVisible();
  await page.keyboard.press("ArrowRight");
  await expect(page.locator(".lb-count")).toHaveText("2 of 56");
  await page.keyboard.press("Escape");
  await expect(page.locator("dialog.lb")).toBeHidden();
});

test("pole stojí při omezeném pohybu, tlačítko ho rozhýbe a volba se pamatuje", async ({ page }) => {
  const zmenaPole = async () => {
    const pred = await page.locator(".hero").screenshot();
    await page.waitForTimeout(700);
    return !pred.equals(await page.locator(".hero").screenshot());
  };
  await page.emulateMedia({ reducedMotion: "reduce" });
  await page.setViewportSize({ width: 1280, height: 900 });
  await page.goto(`file://${WEB}proces.html`);
  expect(await zmenaPole()).toBe(false);
  await page.getByRole("button", { name: "Spustit pohyb" }).click();
  await page.mouse.move(0, 0);
  await page.waitForTimeout(500);
  expect(await zmenaPole()).toBe(true);
  await page.goto(`file://${WEB}en/vysledek.html`);
  await page.getByRole("button", { name: "Stop motion" }).click();
  await page.mouse.move(0, 0);
  await page.waitForTimeout(500);
  expect(await zmenaPole()).toBe(false);
});

for (const jazyk of ["", "en/"])
  test(`menu na mobilu ${jazyk || "cs/"}`, async ({ page }) => {
    test.setTimeout(30_000);
    await page.emulateMedia({ reducedMotion: "reduce" });
    for (const sirka of [320, 390]) {
      await page.setViewportSize({ width: sirka, height: 700 });
      await page.goto(`file://${WEB}${jazyk}index.html`);
      const tlacitko = page.getByRole("button", { name: "Menu" }), menu = page.locator("#menu");
      await expect(menu).toBeHidden();
      expect(await page.locator(".brand").evaluate((e) => e.getBoundingClientRect().height)).toBeLessThan(sirka < 390 ? 45 : 30); // na 390 px jméno na jednom řádku
      await tlacitko.click();
      await expect(menu).toBeVisible();
      await expect(tlacitko).toHaveAttribute("aria-expanded", "true");
      expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(sirka);
      await page.screenshot({ path: `${OUT}menu-${jazyk ? "en" : "cs"}-${sirka}.png` });
      await page.keyboard.press("Escape");
      await expect(menu).toBeHidden();
      await expect(tlacitko).toBeFocused();
      await tlacitko.click();
      await page.mouse.click(sirka / 2, 690);
      await expect(menu).toBeHidden();
      await expect(page.locator("dialog.lb")).toBeHidden();
      await tlacitko.click();
      await menu.getByRole("link").nth(4).click();
      await expect(page).toHaveURL(/vysledek\.html$/);
    }
    await expect(page.getByRole("link", { name: "Milan Chvojka" })).toHaveAttribute("href", "https://www.linkedin.com/in/milan-chvojka-382a9b18/");
    await expect(page.locator(".kredit")).toHaveText(jazyk ? "I work on Finance Inspector with Petr Štědrý." : "Na aplikaci Finance Inspector spolupracuju s Petrem Štědrým.");
    await expect(page.locator(".kredit a")).toHaveAttribute("href", "https://www.linkedin.com/in/stedry/");
    await page.locator(".paticka").scrollIntoViewIfNeeded();
    await page.screenshot({ path: `${OUT}paticka-${jazyk ? "en" : "cs"}.png` });
    await page.setViewportSize({ width: 1280, height: 700 });
    await expect(page.locator(".menu-tlacitko")).toBeHidden();
    await expect(page.locator("#menu")).toBeVisible();
  });
