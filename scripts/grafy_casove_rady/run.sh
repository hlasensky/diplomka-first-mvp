#!/usr/bin/env bash
# Vygeneruje grafy do práce (thesis/obrazky-figures/vizualizace-*.pdf) a vzory (docs/vzory-grafu/*.vl.json).
set -euo pipefail
cd "$(dirname "$0")"
uv run --project ../.. --with altair --with vl-convert-python python vega_grafy.py
