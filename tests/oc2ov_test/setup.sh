#!/bin/bash

set -e

echo "====================================="
echo "OpenClaw - OpenViking "
echo "====================================="
echo ""

if [ ! -d "venv" ]; then
    echo "..."
    python -m venv venv
fi

echo "..."
source venv/bin/activate

echo ""
echo " pip..."
pip install --upgrade pip

echo ""
echo "..."
pip install -r requirements.txt

echo ""
echo "..."
pip install pytest-html

echo ""
echo "====================================="
echo ""
echo "====================================="
echo ""
echo ""
echo "  source venv/bin/activate"
echo ""
echo ""
echo "  ./run.sh"
echo ""
