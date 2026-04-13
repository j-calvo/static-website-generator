#!/bin/bash

echo "Building site for local development..."
python3 src/main.py

echo "Starting development server..."
cd docs && python3 -m http.server 8888