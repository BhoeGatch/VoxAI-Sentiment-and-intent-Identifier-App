#!/bin/bash
# Shell script to run VOC Analyzer (Linux/Mac)

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "Python is not installed or not in PATH"
        exit 1
    fi
    PYTHON_CMD="python"
else
    PYTHON_CMD="python3"
fi

# Change to script directory
cd "$(dirname "$0")"

# Run the main VOC analyzer with provided arguments
$PYTHON_CMD src/voc_main.py "$@"