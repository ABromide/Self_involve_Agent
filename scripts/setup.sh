#!/usr/bin/env bash
set -euo pipefail

PROJECT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
VENV_DIR="${PROJECT_DIR}/.venv"

if command -v python3.13 >/dev/null 2>&1; then
  PYTHON_COMMAND="python3.13"
else
  PYTHON_COMMAND="python3"
fi

if [[ -z "${PIP_CERT:-}" && -f /etc/ssl/cert.pem ]]; then
  export PIP_CERT="/etc/ssl/cert.pem"
fi

"${PYTHON_COMMAND}" -m venv "${VENV_DIR}"
"${VENV_DIR}/bin/python" -m pip install --upgrade pip
"${VENV_DIR}/bin/python" -m pip install -e "${PROJECT_DIR}[dev]"
