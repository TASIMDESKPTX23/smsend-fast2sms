#!/bin/bash
set -e

echo "Checking Python..."

if command -v python >/dev/null 2>&1; then
    PYTHON_CMD="python"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON_CMD="python3"
else
    echo "Python is not installed."
    echo "On Termux, run: pkg update && pkg install python"
    exit 1
fi

echo "No external Python libraries are required."

if [[ -z "$FAST2SMS_API_KEY" ]]; then
    echo "FAST2SMS_API_KEY is not set."
    echo "Run this first, replacing YOUR_FAST2SMS_API_KEY with your current Fast2SMS key:"
    echo "export FAST2SMS_API_KEY='YOUR_FAST2SMS_API_KEY'"
    exit 1
fi

echo "Running smsend.py..."
"$PYTHON_CMD" smsend.py || { echo "Failed to run smsend.py"; exit 1; }

echo "Setup completed successfully."
