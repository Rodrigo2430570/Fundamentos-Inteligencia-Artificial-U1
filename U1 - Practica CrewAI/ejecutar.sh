#!/usr/bin/env bash
set -eu

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
exec >> cron.log 2>&1
exec 9>.ejecucion.lock
if ! flock -n 9; then
    printf '%s | Ya hay una ejecución en curso.\n' "$(date -Is)"
    exit 0
fi

printf '\n%s | Inicio de la práctica\n' "$(date -Is)"
python_proyecto="${PYTHON_CREWAI:-.venv/bin/python}"
if [[ ! -x "$python_proyecto" && -z "${PYTHON_CREWAI:-}" ]]; then
    python_proyecto=python3
fi
exec "$python_proyecto" main.py "$@"
