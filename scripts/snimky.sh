#!/bin/bash
# Vyfotí obrázky pro sdílení odkazu (docs/img/nahled-cs.jpg a nahled-en.jpg) z předlohy stavba/nahled.html.
set -euo pipefail
cd "$(dirname "$0")/.."
npx playwright test -c stavba/nahled.config.ts "$@"
