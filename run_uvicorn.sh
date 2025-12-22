#!/bin/bash
export PATH=$PATH:/home/rampr/.local/bin
export INSTALL_DOCKER=0
export RUNTIME=local
export PYTHONPATH=.
cd /home/rampr/projects/vibengineering
poetry run uvicorn vibengineering.server.listen:app --host 0.0.0.0 --port 3000 --log-level debug
