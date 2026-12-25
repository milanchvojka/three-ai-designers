import { test } from "@playwright/test";
import { existsSync, mkdirSync, readFileSync, readdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

// Každou obrazovku návrhu B vyfotí česky (kontrola proti originálu) a anglicky: texty se vymění na hotové stránce podle preklad-B.json.
const ZDE = __dirname;
const OUT = "/tmp/claude-501/anglicky/B"; // ne test-results: ten maže každý běh testů aplikace
const canvas = JSON.parse(readFileSync("/tmp/claude-501/navrh-b/contributors/milan/prototypes/finance-inspector-v1/canvases/navrh-v1.canvas.json", "utf8"));
type Frame = { id: string; type: string; label: string; ref: { path: string; id: string; export?: string } };
const frames: Frame[] = canvas.sections.flatMap((s: any) => s.rows.flatMap((r: any) => r.frames)).filter((f: Frame) => f.type === "composition");
const soubory = readdirSync(join(ZDE, "../docs/img/B")).filter((f) => f.endsWith(".png")).sort();
if (frames.length !== soubory.length) throw new Error(`Obrazovek je ${frames.length}, originálů ${soubory.length}`);
const mapa = existsSync(join(ZDE, "preklad-B.json")) ? JSON.parse(readFileSync(join(ZDE, "preklad-B.json"), "utf8")) : {};
for (const d of ["cs", "en", "texty"]) mkdirSync(join(OUT, d), { recursive: true });

const poradi: Record<string, number> = {};
frames.forEach((f) => {
  const cislo = f.label.match(/^F(\d+)/)![1].padStart(2, "0");
  poradi[cislo] = (poradi[cislo] ?? 0) + 1;
  const soubor = soubory.find((s) => s.startsWith(`F${cislo}-${poradi[cislo]}-`))!;
  test(`${soubor} ${f.label}`, async ({ page }) => {
    await page.setViewportSize({ width: 1280, height: 800 });
    const q = new URLSearchParams({ frame: f.id, canvas: canvas.id, ref: f.ref.path, id: f.ref.id, export: f.ref.export ?? "default", tokens: "default" });
    await page.goto(`/frame.html?${q}`, { waitUntil: "networkidle" });
    await page.waitForTimeout(500);
    await page.screenshot({ path: join(OUT, "cs", soubor) });
    const texty = await page.evaluate(({ mapa, ram }) => {
      const cisty = (s: string) => s.replace(/[\u00a0\u202f]/g, " ").replace(/\s+/g, " ").trim();
      const ven: string[] = [];
      const preloz = (s: string) => prelozText(s).replace(/Kč/g, "CZK");
      const prelozText = (s: string) => {
        const k = cisty(s);
        if (!k) return s;
        ven.push(k);
        const vyjimka = mapa[`${ram}|${k}`]; // jeden český text, na každé obrazovce jiný význam (Kategorie: záložka, nebo sloupec)
        if (vyjimka) return vyjimka;
        return k in mapa ? s.match(/^\s*/)![0] + mapa[k] + s.match(/\s*$/)![0] : s;
      };
      const w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
      const uzly: Text[] = [];
      while (w.nextNode()) if (!["SCRIPT", "STYLE"].includes(w.currentNode.parentElement!.tagName)) uzly.push(w.currentNode as Text);
      for (const u of uzly) u.data = preloz(u.data);
      document.querySelectorAll<HTMLInputElement>("input, textarea").forEach((i) => {
        if (i.placeholder) i.placeholder = preloz(i.placeholder);
        if (i.value && i.type !== "checkbox" && i.type !== "radio") i.value = preloz(i.value);
      });
      return ven;
    }, { mapa, ram: `F${Number(cislo)}` });
    await page.waitForTimeout(300);
    const preteka = await page.evaluate(() => [...document.querySelectorAll<HTMLElement>("body *")].filter((e) => e.scrollWidth > e.clientWidth + 1 && e.clientWidth > 1 && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent!.trim()) && getComputedStyle(e).display !== "inline").map((e) => e.textContent));
    writeFileSync(join(OUT, "texty", soubor + ".json"), JSON.stringify({ name: soubor, texts: texty, preteka }, null, 1));
    await page.screenshot({ path: join(OUT, "en", soubor) });
  });
});
