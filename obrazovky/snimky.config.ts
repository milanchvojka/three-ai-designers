import { defineConfig } from "@playwright/test";

// Anglické snímky návrhu B. Zdroj je verze z Design OS, kterou hodnotila rada (commit e49dde3), rozbalená mimo repo:
//   git -C ../finance-inspector-ui archive e49dde3 | tar -x -C /tmp/claude-501/navrh-b   (a k tomu kopie node_modules)
// Spouští se z kořene repa: ./scripts/run-e2e.sh --config design/srovnani-v1/anglicky/snimky.config.ts
export default defineConfig({
  testDir: ".",
  testMatch: "*.snap.ts",
  outputDir: "../../../test-results/anglicky-run",
  fullyParallel: true,
  workers: 4,
  timeout: 60_000,
  use: { browserName: "chromium", baseURL: "http://localhost:5199" },
  webServer: { command: "npm run tokens && npx vite --port 5199 --strictPort", cwd: "/tmp/claude-501/navrh-b", url: "http://localhost:5199/frame.html", reuseExistingServer: false, timeout: 60_000 },
});
