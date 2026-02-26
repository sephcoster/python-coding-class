#!/bin/bash
cd "$(dirname "$0")"

if [ ! -f ".venv/bin/python" ]; then
    echo "Run ./setup.sh first to install dependencies."
    exit 1
fi

(sleep 1.5 && open http://localhost:5000) &
.venv/bin/python server.py
