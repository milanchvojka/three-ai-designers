#!/bin/bash
# Testy webu; další argumenty jdou Playwrightu.
set -euo pipefail
cd "$(dirname "$0")/.."
npx playwright test "$@"
