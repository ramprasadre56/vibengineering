#!/bin/bash
export PATH=$PATH:/home/rampr/.local/bin
export RUNTIME=local
export PYTHONPATH=.
export SERVE_FRONTEND=false
export SKIP_DEPENDENCY_CHECK=1
cd /home/rampr/projects/vibengineering
echo "Starting backend in debug mode (skipping dependency checks)..."
poetry run uvicorn vibengineering.server.listen:app --host 0.0.0.0 --port 3000 --log-level debug
