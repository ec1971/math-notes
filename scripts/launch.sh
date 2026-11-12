#!/usr/bin/env bash
set -euo pipefail
PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CONDA_BIN="${CONDA_EXE:-/opt/miniconda3/bin/conda}"
if [[ ! -x "$CONDA_BIN" ]]; then
  CONDA_BIN="$(command -v conda || true)"
fi
if [[ -z "$CONDA_BIN" || ! -x "$CONDA_BIN" ]]; then
  echo "Conda is required. Install Miniconda, then create the environment from environment.yml." >&2
  exit 1
fi
cd "$PROJECT_DIR"
exec "$CONDA_BIN" run --no-capture-output -n math-viz python -m jupyterlab "$@"
