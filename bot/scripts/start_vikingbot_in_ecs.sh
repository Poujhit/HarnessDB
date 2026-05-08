#!/bin/bash

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"
echo "Uv sync..."
uv sync

echo "Activating virtual environment..."
source "$PROJECT_ROOT/.venv/bin/activate"

LOG_DIR="$HOME/logs"
mkdir -p "$LOG_DIR"
LOG_FILE="$LOG_DIR/output.log"

echo "Killing existing vikingbot gateway processes..."
pkill -f "vikingbot gateway" || true
pkill -f "uvicorn" || true
pkill -f "agfs" || true

sleep 1

echo "Starting vikingbot gateway..."
nohup vikingbot gateway > "$LOG_FILE" 2>&1 &
PID=$!

echo "VikingBot gateway started with PID: $PID"
echo "Log file: $LOG_FILE"
echo ""
echo "Tailing log file (Ctrl+C to exit)..."
echo "========================================"

tail -f "$LOG_FILE"
