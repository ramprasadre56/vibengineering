#!/bin/bash
# This hook was installed by Vibengineering
# It calls the pre-commit script in the .vibengineering directory

if [ -x ".vibengineering/pre-commit.sh" ]; then
    source ".vibengineering/pre-commit.sh"
    exit $?
else
    echo "Warning: .vibengineering/pre-commit.sh not found or not executable"
    exit 0
fi
