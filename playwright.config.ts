import { defineConfig, devices } from "@playwright/test";

// Kontrola webu v docs/ (statické soubory, bez serveru). Spouští se z kořene repa: ./scripts/run-e2e.sh
export default defineConfig({
  testDir: "stavba",
  testMatch: "*.snap.ts",
  fullyParallel: true, // statické stránky, testy na sobě nezávisí
  workers: 4,
  timeout: 60_000,
  reporter: "list",
  projects: [{ name: "webkit", use: { ...devices["Desktop Safari"] } }],
});
