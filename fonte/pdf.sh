#!/bin/bash
# Gera site/livy-games-ajuda.pdf a partir de site/guia.html, com o Chrome do PC em modo headless.
set -e
cd "$(dirname "$0")/.."
python fonte/montar.py
CHROME="${CHROME:-/c/Program Files/Google/Chrome/Application/chrome.exe}"
"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer --print-to-pdf="$(pwd -W 2>/dev/null || pwd)/site/livy-games-ajuda.pdf" "file:///$(pwd -W 2>/dev/null || pwd)/site/guia.html"
ls -la site/livy-games-ajuda.pdf
