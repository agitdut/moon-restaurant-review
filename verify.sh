#!/bin/sh
# Determinism check: run main.py twice, outputs must be byte-identical.
set -eu
cd "$(dirname "$0")"
rm -rf /tmp/moon-review-a /tmp/moon-review-b
mkdir -p /tmp/moon-review-a /tmp/moon-review-b
OUTDIR=/tmp/moon-review-a python3 main.py
OUTDIR=/tmp/moon-review-b python3 main.py
cmp /tmp/moon-review-a/entry.txt /tmp/moon-review-b/entry.txt && echo "deterministic: byte-identical"
