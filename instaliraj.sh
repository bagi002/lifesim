#!/usr/bin/env bash
# Skine ono sto igri treba (oko 40 MB).   bash instaliraj.sh          dodatno za pravljenje likova i svijeta: bash instaliraj.sh izrada
set -e
cd "$(dirname "$0")"
command -v npm >/dev/null || { echo "Treba Node.js (npm)."; exit 1; }
command -v python3 >/dev/null || { echo "Treba Python 3."; exit 1; }
PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1 npm ci --no-fund --no-audit
if [ "$1" = izrada ]; then
  mkdir -p alati; [ -d alati/vrm-avatar-maker ] || git clone --depth 1 https://github.com/ffunch/vrm-avatar-maker alati/vrm-avatar-maker
  (cd alati/vrm-avatar-maker && npm install --no-fund --no-audit)
  [ -d alati/venv ] || python3 -m venv alati/venv; alati/venv/bin/pip install -q numpy pillow scipy
  echo "Za svijet treba i Blender (alati_izrade/kuca.py i ostalo). Vidi POGON.md."
fi
echo "Gotovo. Pokreni: bash igraj.sh"
