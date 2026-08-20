#!/bin/bash

# Terminate on error
set -e

echo "=== Git Automation Setup ==="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "Error: git is not installed." >&2
    exit 1
fi

# Check if .git exists
if [ ! -d .git ]; then
    echo "Initializing new Git repository..."
    git init
    git branch -M main
else
    echo "Git repository already initialized."
fi

# Add all files to staging
echo "Staging files..."
git add .

# Check if there are changes to commit
if git diff --cached --quiet; then
    echo "No changes to commit."
else
    echo "Committing changes..."
    git commit -m "docs: add professional documentation hub and git automation"
fi

# Manage remote origin
REMOTE_URL=$(git remote get-url origin 2>/dev/null || true)

if [ -z "$REMOTE_URL" ]; then
    echo ""
    echo "No Git remote 'origin' found."
    echo "Please enter the URL of your remote Git repository (e.g. https://github.com/username/repo.git):"
    read -r input_remote_url
    if [ -n "$input_remote_url" ]; then
        git remote add origin "$input_remote_url"
        echo "Added remote origin: $input_remote_url"
        REMOTE_URL=$input_remote_url
    else
        echo "No remote URL provided. Skipping push."
        exit 0
    fi
else
    echo "Using existing remote origin: $REMOTE_URL"
fi

# Determine current branch
CURRENT_BRANCH=$(git branch --show-current)

# Attempt to push
echo "Pushing changes to remote branch '$CURRENT_BRANCH'..."
git push -u origin "$CURRENT_BRANCH"

echo "=== Git Automation Successful! ==="
