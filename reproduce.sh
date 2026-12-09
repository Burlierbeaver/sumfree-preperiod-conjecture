#!/usr/bin/env bash
# Re-run the main verification script and compare its output with the archived log.
set -euo pipefail
cd "$(dirname "$0")/code"
tmp="$(mktemp)"
echo "Running verify_sumfree.py (about 4 minutes) ..."
python3 verify_sumfree.py > "$tmp"
if diff -q "$tmp" "../results/verify_sumfree.txt" > /dev/null; then echo "OK        results/verify_sumfree.txt reproduced exactly"; rm -f "$tmp"
else echo "MISMATCH  results/verify_sumfree.txt differs from the archived log"; rm -f "$tmp"; exit 1; fi
