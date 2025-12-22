#!/bin/bash
export INSTALL_DOCKER=0
export RUNTIME=local
export PYTHONPATH=.
cd /home/rampr/projects/vibengineering
/home/rampr/.cache/pypoetry/virtualenvs/vibengineering-ai-cna1d5Me-py3.12/bin/uvicorn vibengineering.server.listen:app --host 0.0.0.0 --port 3000
