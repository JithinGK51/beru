#!/bin/bash

echo "========================================"
echo "           Beru AI Launcher"
echo "========================================"
echo ""
echo "Starting Beru AI Main Controller..."
echo "This will automatically run all systems!"
echo ""
echo "Press Ctrl+C to stop at any time"
echo ""

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    if ! command -v python &> /dev/null; then
        echo "❌ Python is not installed or not in PATH"
        echo "Please install Python 3.8 or higher"
        exit 1
    else
        PYTHON_CMD="python"
    fi
else
    PYTHON_CMD="python3"
fi

# Check if main.py exists
if [ ! -f "main.py" ]; then
    echo "❌ main.py not found in current directory"
    echo "Please run this script from the Beru AI directory"
    exit 1
fi

echo "🚀 Launching Beru AI..."
echo ""

# Run Beru AI
$PYTHON_CMD main.py

echo ""
echo "👋 Beru AI has stopped"
