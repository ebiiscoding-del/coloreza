#!/bin/bash
set -e

echo "Installing coloreza..."

# Check dependencies
if ! command -v eza &>/dev/null; then
  echo "Error: eza is not installed. Install it first: brew install eza"
  exit 1
fi

if ! command -v python3 &>/dev/null; then
  echo "Error: python3 is not installed."
  exit 1
fi

# Copy script
cp coloreza.py ~/.coloreza.py
chmod +x ~/.coloreza.py

# Add to zshrc if not already present
if ! grep -q "coloreza" ~/.zshrc; then
  cat >> ~/.zshrc << 'ZSHRC'

# ── coloreza: colored icons, white filenames ──
function ls() {
  script -q /dev/null eza -TL 5 --icons --color=always --group-directories-first "$@" | python3 ~/.coloreza.py
}
ZSHRC
  echo "Added ls function to ~/.zshrc"
fi

echo "Done! Run 'source ~/.zshrc' to apply."
