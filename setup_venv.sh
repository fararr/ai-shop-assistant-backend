#!/usr/bin/env bash
#
# Python virtual environment setup
#
# Usage:
#   ./setup_venv.sh [python_version]
#
# Example:
#   ./setup_venv.sh 3.11
#

set -e  # Exit on error
PYTHON_VERSION=${1:-python3}
VENV_DIR=".venv"
REQ_FILE="requirements.txt"

echo "Setting up Python environment..."

# Check Python availability
if ! command -v "$PYTHON_VERSION" &> /dev/null; then
  echo "$PYTHON_VERSION not found. Install it first (brew install python)."
  exit 1
fi

# Create venv if missing
if [ ! -d "$VENV_DIR" ]; then
  echo "Creating virtual environment..."
  "$PYTHON_VERSION" -m venv "$VENV_DIR"
else
  echo "Virtual environment already exists."
fi

# Activate environment
echo "Activating environment..."
source "$VENV_DIR/bin/activate"

# Install dependencies if requirements.txt exists
if [ -f "$REQ_FILE" ]; then
  echo "Installing from $REQ_FILE..."
  pip install --upgrade pip
  pip install -r "$REQ_FILE"
else
  echo "No $REQ_FILE found. Skipping dependency install."
fi

# Show done
echo
echo "Environment ready!"
echo "To activate: source $VENV_DIR/bin/activate"
echo "To deactivate: deactivate"
echo
