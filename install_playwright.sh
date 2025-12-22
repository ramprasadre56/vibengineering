#!/bin/bash
export PATH=$PATH:/home/rampr/.local/bin
cd /home/rampr/projects/vibengineering
poetry run playwright install chromium --with-deps
