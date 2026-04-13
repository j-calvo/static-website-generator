#!/bin/bash

echo "Building site for production..."

# Replace "your-repo-name" with your actual GitHub repository name
REPO_NAME="static-website-generator"

echo "Building with basepath: /$REPO_NAME/"
python3 src/main.py "/$REPO_NAME/"

echo "Production build completed!"
echo "Site built in docs/ directory for GitHub Pages"