#!/bin/bash
export PYTHONPATH=.
cd /home/rampr/projects/vibengineering
/home/rampr/.cache/pypoetry/virtualenvs/vibengineering-ai-cna1d5Me-py3.12/bin/python -c "from vibengineering.server.listen import app; print('app imported')" 2>&1
