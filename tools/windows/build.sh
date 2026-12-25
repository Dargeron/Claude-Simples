#!/usr/bin/env bash
# Packs web/ as a Windows app: tools/windows/build.sh  ->  build/Simples-<version>-windows.zip
# The Windows runtime (Electron) is fetched once and checked against Electron's own checksum list.
set -euo pipefail
cd "$(dirname "$0")/../.."
E=45.8.2; V=$(cat web/VERSION); N=electron-v$E-win32-x64.zip; C=${ELECTRON_CACHE:-$HOME/.cache/simples}
U=https://github.com/electron/electron/releases/download/v$E; mkdir -p "$C" build
[ -f "$C/$N" ] || curl -fsSL --retry 3 -o "$C/$N" "$U/$N"
curl -fsSL --retry 3 -o "$C/SHASUMS256.txt" "$U/SHASUMS256.txt"
(cd "$C" && grep -F "*$N" SHASUMS256.txt | sha256sum -c -)
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT; D=$T/Simples; mkdir "$D"
unzip -q "$C/$N" -d "$D"; mv "$D/electron.exe" "$D/Simples.exe"; rm -f "$D/resources/default_app.asar"
find "$D/locales" -type f ! -name en-US.pak -delete
mkdir "$D/resources/app"; cp -r web "$D/resources/app/game"; cp tools/windows/main.cjs "$D/resources/app/"
echo "{\"name\":\"simples\",\"productName\":\"Simples\",\"version\":\"$V\",\"main\":\"main.cjs\"}" > "$D/resources/app/package.json"
O=$PWD/build/Simples-$V-windows.zip; rm -f "$O"; (cd "$T" && zip -q -9 -r "$O" Simples); ls -l "$O"
