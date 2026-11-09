#!/bin/bash
# Build what is given to Albert: a Windows zip and an Android APK, after the bot tests pass.
#   tools/unity/release.sh 0.5        -> unity/Builds/Simples-0.5-Windows.zip, unity/Builds/Simples-0.5.apk
# Before: bump the versions in unity/Assets/Simples/Editor/BuildPlayer.cs (bundleVersion twice, bundleVersionCode +1).
. "$(dirname "$0")/common.sh"
ver="${1:?version, e.g. 0.5}"
"$REPO/tools/unity/build.sh" || exit 1
for t in nightdemo inputprobe; do
	"$REPO/tools/unity/run.sh" $t > "$OUT/$t.txt" 2>&1
	if grep -q "FAILED\|Exception" "$OUT/$t.txt" || ! grep -q "all checks passed\|finished" "$OUT/$t.txt"; then
		echo "TEST $t FAILED:"; cat "$OUT/$t.txt"; [ -z "$FORCE" ] && exit 1
	fi
	echo "test $t ok"
done
rm -rf "$REPO/unity/Builds/Windows"
editor BuildPlayer.Windows win
grep "BuildPlayer: " "$OUT/win.log" | grep -v EditorTools
(cd "$REPO/unity/Builds" && rm -f "Simples-$ver-Windows.zip" && zip -qr "Simples-$ver-Windows.zip" Windows -x "*DoNotShip*") && ls -la "$REPO/unity/Builds/Simples-$ver-Windows.zip"
editor BuildPlayer.Android android -buildTarget Android
grep "BuildPlayer: " "$OUT/android.log" | grep -v EditorTools
cp "$REPO/unity/Builds/Android/Simples-Prototype.apk" "$REPO/unity/Builds/Simples-$ver.apk" && ls -la "$REPO/unity/Builds/Simples-$ver.apk"
rm -rf "$REPO"/unity/Builds/*/*DoNotShip*
df -h / | tail -1
