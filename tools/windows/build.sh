#!/usr/bin/env bash
# Makes the Windows installer from web/: tools/windows/build.sh  ->  build/Simples-Setup.exe
# Needs node, unzip and makensis (apt install nsis). Electron is fetched once and checked against its own checksum list.
set -euo pipefail
cd "$(dirname "$0")/../.."
H=$PWD/tools/windows; E=45.8.2; V=$(cat web/VERSION); N=electron-v$E-win32-x64.zip; C=${ELECTRON_CACHE:-$HOME/.cache/simples}
U=https://github.com/electron/electron/releases/download/v$E; mkdir -p "$C" build
[ -f "$C/$N" ] || curl -fsSL --retry 3 -o "$C/$N" "$U/$N"
curl -fsSL --retry 3 -o "$C/SHASUMS256.txt" "$U/SHASUMS256.txt"
(cd "$C" && grep -F "*$N" SHASUMS256.txt | sha256sum -c -)
(cd "$H" && npm ci --silent)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; D=$T/Simples; mkdir "$D"
unzip -q "$C/$N" -d "$D"; mv "$D/electron.exe" "$D/Simples.exe"; rm -f "$D/resources/default_app.asar"
find "$D/locales" -type f ! -name en-US.pak -delete
node "$H/brand.mjs" "$D/Simples.exe" "$H/icon.ico" "$V"
mkdir "$D/resources/app"; cp -r web "$D/resources/app/game"; cp "$H"/{main,preload}.cjs "$H/icon.png" "$D/resources/app/"
echo "{\"name\":\"simples\",\"productName\":\"Simples\",\"version\":\"$V\",\"main\":\"main.cjs\"}" > "$D/resources/app/package.json"
makensis -V2 -NOCD -DVERSION="$V" -DSRC="$D" -DICON="$H/icon.ico" -DOUT="$PWD/build/Simples-Setup.exe" "$H/installer.nsi"
ls -l build/Simples-Setup.exe
