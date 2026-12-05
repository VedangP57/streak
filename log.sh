#!/usr/bin/env bash
# Append today's date to the README log (once per day), then commit and push.
set -euo pipefail
cd "$(dirname "$0")"
today=$(date +%F)
if grep -qx -- "- $today" README.md; then
  echo "already logged $today"
  exit 0
fi
echo "- $today" >> README.md
git add README.md
git commit -q -m "Log $today"
git push -q
echo "logged $today"
