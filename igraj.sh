#!/usr/bin/env bash
# Pokrece igru u posebnom prozoru.   bash igraj.sh
set -e
cd "$(dirname "$0")"
V=${VRATA:-8095}
CH=$(command -v google-chrome || command -v google-chrome-stable || command -v chromium || command -v chromium-browser || true)
[ -n "$CH" ] || { echo "Treba Google Chrome da bi igra radila."; exit 1; }
[ -d node_modules/three ] || { echo "Nedostaju dijelovi. Pokreni prvo: bash instaliraj.sh"; exit 1; }
if ! curl -sf -o /dev/null "http://127.0.0.1:$V/w/index.html"; then
  python3 posluzi.py "$V" & S=$!; trap 'kill $S 2>/dev/null || true' EXIT
  for _ in $(seq 40); do curl -sf -o /dev/null "http://127.0.0.1:$V/w/index.html" && break; sleep .1; done
fi
# Ako postoji NVIDIA, crtanje ide na nju. Prozor tada mora ici preko x11: sa Waylandom Chrome na njoj ne da 3D.
GR=()
if [ -f /usr/share/vulkan/icd.d/nvidia_icd.json ] && [ -n "$DISPLAY" ]; then
  export __NV_PRIME_RENDER_OFFLOAD=1 __GLX_VENDOR_LIBRARY_NAME=nvidia VK_DRIVER_FILES=/usr/share/vulkan/icd.d/nvidia_icd.json; GR=(--ozone-platform=x11 --use-angle=vulkan)
fi
PROFIL=${PROFIL:-$PWD/out/profil}; mkdir -p "$PROFIL"
"$CH" --app="http://127.0.0.1:$V/w/index.html" --user-data-dir="$PROFIL" --no-first-run --no-default-browser-check --start-maximized \
  --ignore-gpu-blocklist "${GR[@]}" --autoplay-policy=no-user-gesture-required --disable-background-timer-throttling "$@" >/dev/null 2>&1 || true
