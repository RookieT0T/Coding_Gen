#!/bin/bash

PYTHON_SCRIPT="main.py"

OUTPUT_FILE="output.txt"

for i in {1..100}
do
    echo "Running iteration $i..." | tee -a "$OUTPUT_FILE"
    python3 "$PYTHON_SCRIPT" >> "$OUTPUT_FILE" 2>&1
done