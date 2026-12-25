import { defineConfig, devices } from "@playwright/test";

// Obrázky pro sdílení odkazu. Mimo běžné testy, protože přepisují soubory v docs/. Spouští se ./scripts/snimky.sh
export default defineConfig({
  testDir: ".",
  testMatch: "nahled.foto.ts",
  reporter: "list",
  projects: [{ name: "webkit", use: { ...devices["Desktop Safari"], viewport: { width: 1200, height: 630 }, deviceScaleFactor: 2 } }],
});
