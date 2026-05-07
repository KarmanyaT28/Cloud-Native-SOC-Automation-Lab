#!/bin/bash

set -e

echo "===================================="
echo " SOC IOC Enrichment Pipeline Started "
echo "===================================="

PROJECT_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

cd "$PROJECT_ROOT"

echo "[+] Project root: $PROJECT_ROOT"

echo "[+] Creating output directory..."
mkdir -p output

echo "[+] Running IOC enrichment engine..."
python3 app/main.py

echo "[+] Pipeline completed successfully."

echo "===================================="
echo " Results stored in output/ioc_results.db "
echo "===================================="
