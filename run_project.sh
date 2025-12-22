#!/bin/bash
export PATH=$PATH:/home/rampr/.local/bin
export INSTALL_DOCKER=0
export RUNTIME=local
export INSTALL_PLAYWRIGHT=0
cd /home/rampr/projects/vibengineering

echo "Forcing poetry lock..."
poetry lock

echo "Installing dependencies..."
poetry install --with dev,test,runtime

echo "Building project..."
make build

echo "Running project..."
make run
