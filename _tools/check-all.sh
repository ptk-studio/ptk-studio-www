#!/usr/bin/env bash
# Runs the three site checks that used to run on GitHub: blog tags, footer, spacing.
# Usage: _tools/check-all.sh            (uses python3)
#        PYTHON=/path/to/python _tools/check-all.sh   (an interpreter that has Playwright and its Chromium)
# Exits non-zero if any check fails, or if Playwright is missing for the spacing check.
set -u
cd "$(dirname "$0")/.."
PYTHON="${PYTHON:-python3}"
failed=0

run() {
  echo "== $1"
  shift
  if "$@"; then
    echo "ok"
  else
    echo "FAILED (exit $?)"
    failed=1
  fi
}

run "check-blog-tags" "$PYTHON" -B _tools/check-blog-tags.py
run "check-footer" "$PYTHON" -B _tools/check-footer.py
if "$PYTHON" -B -c "import playwright.sync_api" 2>/dev/null; then
  run "check-spacing" "$PYTHON" -B _tools/check-spacing.py
else
  echo "== check-spacing"
  echo "FAILED: Playwright is missing for $PYTHON. Set PYTHON to an interpreter that has it (pip install playwright && playwright install chromium)."
  failed=1
fi

if [ "$failed" -ne 0 ]; then
  echo "Some checks failed."
  exit 1
fi
echo "All checks passed."
