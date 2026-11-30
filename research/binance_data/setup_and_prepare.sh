#!/usr/bin/env bash
# Reproducible install + data preparation for permanent private storage.
# Usage: ./setup_and_prepare.sh [DATA_ROOT]      (default: $HOME/binance_data)
# Needs: Python 3.10+, ~5 GB free disk, access to data.binance.vision. Touches nothing outside DATA_ROOT.
set -euo pipefail
REPO_DIR="$(cd "$(dirname "$0")" && pwd)"
DATA_ROOT="${1:-$HOME/binance_data}"
PY="${PYTHON:-python3}"
JOBS="${JOBS:-2}"                      # parallel coins; each needs ~3 GB RAM
SYMS="BTCUSDT ETHUSDT BNBUSDT SOLUSDT XRPUSDT DOGEUSDT ADAUSDT TRXUSDT LINKUSDT LTCUSDT"
mkdir -p "$DATA_ROOT/manifest"

echo "[1/7] Python environment"
[ -x "$DATA_ROOT/.venv/bin/python" ] || "$PY" -m venv "$DATA_ROOT/.venv"
VPY="$DATA_ROOT/.venv/bin/python"
"$VPY" -m pip install -q -r "$REPO_DIR/requirements.txt"

echo "[2/7] Tests (synthetic data only)"
"$VPY" -m pytest -q -p no:cacheprovider "$REPO_DIR/tests"

echo "[3/7] Manifest"
cp "$REPO_DIR/manifest/download_manifest.csv" "$DATA_ROOT/manifest/download_manifest.csv"

echo "[4/7] Download exactly the manifest files; verify every SHA-256 (verified files are skipped)"
"$VPY" -I "$REPO_DIR/pipeline/fetch_from_manifest.py" "$DATA_ROOT"

echo "[5/7] Build official + reconstructed Parquet datasets"
for s in $SYMS; do echo "$s"; done | xargs -P "$JOBS" -I{} "$VPY" -I "$REPO_DIR/pipeline/build.py" "$DATA_ROOT" {}

echo "[6/7] Reports"
"$VPY" -I "$REPO_DIR/pipeline/feb2018.py" "$DATA_ROOT" >/dev/null
"$VPY" -I "$REPO_DIR/pipeline/discrepancy.py" "$DATA_ROOT"
"$VPY" -I "$REPO_DIR/pipeline/report.py" "$DATA_ROOT"

echo "[7/7] Compare outputs with the committed hashes"
# Existing hashes are the historical V1 baseline; changed quality flags require
# a separately reviewed V2 baseline. Never announce success on a mismatch.
"$VPY" -I "$REPO_DIR/pipeline/verify_outputs.py" "$DATA_ROOT" "$REPO_DIR/OUTPUT_SHA256SUMS"
echo "Done. Data is in $DATA_ROOT"
