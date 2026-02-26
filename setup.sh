#!/bin/bash
set -e

echo ""
echo "  🐍 Python Coding Class — Setup"
echo "  ================================"
echo ""

# Check Python 3 exists
if ! command -v python3 &>/dev/null; then
    echo "  ✗ Python 3 not found."
    echo "    Install it from: https://www.python.org/downloads/"
    exit 1
fi

# Check Python >= 3.10
PY_VER=$(python3 -c "import sys; print(sys.version_info.major * 100 + sys.version_info.minor)")
if [ "$PY_VER" -lt 310 ]; then
    PY_HUMAN=$(python3 -c "import sys; print('.'.join(map(str, sys.version_info[:3])))")
    echo "  ✗ Python $PY_HUMAN found, but 3.10 or newer is required."
    echo "    Upgrade from: https://www.python.org/downloads/"
    exit 1
fi

echo "  ✓ Python $(python3 -c 'import sys; print(".".join(map(str, sys.version_info[:3])))')"

# Create venv if needed
if [ ! -d ".venv" ]; then
    echo "  Creating virtual environment..."
    python3 -m venv .venv
fi

# Install dependencies
echo "  Installing dependencies..."
.venv/bin/pip install -q -r requirements.txt

# Make run.sh executable
chmod +x run.sh

echo ""
echo "  ✓ Setup complete!"
echo ""
echo "  Run:  ./run.sh"
echo ""

# Offer to start now
printf "  Start the app now? (y/n) "
read -r answer
if [ "$answer" = "y" ] || [ "$answer" = "Y" ]; then
    exec ./run.sh
fi
