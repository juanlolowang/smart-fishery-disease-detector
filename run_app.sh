#!/bin/bash
# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$SCRIPT_DIR"

# Ensure PYTHONPATH includes the project root
export PYTHONPATH="$SCRIPT_DIR:$PYTHONPATH"

echo "Using project directory: $SCRIPT_DIR"
echo "Starting Smart Fishery Disease Detector..."

# Start FastAPI in background
./venv/bin/python api/main.py &
API_PID=$!

echo "API started with PID: $API_PID"

# Start Streamlit
./venv/bin/python -m streamlit run app/dashboard.py --server.port 8501

# Cleanup on exit
# Note: trap will kill API_PID when this script is stopped (Ctrl+C)
trap "kill $API_PID" EXIT
