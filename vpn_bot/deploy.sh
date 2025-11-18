#!/bin/bash

# Exit on any error
set -e

# --- Configuration ---
PYTHON_ENV="venv"
REQUIREMENTS_FILE="requirements.txt"
MAIN_SCRIPT="main.py"

# --- Functions ---

# Function to check if a command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# --- Script Start ---
echo "🚀 Starting deployment..."

# 1. Check for Python 3
if ! command_exists python3; then
    echo "❌ Python 3 is not installed. Please install it to continue."
    exit 1
fi

# 2. Create and activate a virtual environment
if [ ! -d "$PYTHON_ENV" ]; then
    echo "🐍 Creating Python virtual environment..."
    python3 -m venv "$PYTHON_ENV"
fi

echo "Activating virtual environment..."
source "$PYTHON_ENV/bin/activate"

# 3. Install dependencies
if [ -f "$REQUIREMENTS_FILE" ]; then
    echo "📦 Installing dependencies from $REQUIREMENTS_FILE..."
    pip install -r "$REQUIREMENTS_FILE"
else
    echo "⚠️ requirements.txt not found. Skipping dependency installation."
fi

# 4. Run the bot
echo "🤖 Starting the bot..."
python3 -m vpn_bot.main

echo "✅ Deployment finished."
