#!/bin/bash
# Set a fresh machine up to build and test Simples: Ubuntu 24.04, x86-64, about 20 GB of free disk,
# 30 to 60 minutes (most of it downloads, and Unity importing the project the first time).
#   tools/unity/setup.sh        installs what is missing, then says what a person still has to do
#
# This was written from what was done by hand on the machine that built 0.1 to 0.5.3. Run there, it
# finds everything in place and changes nothing. It has NOT been run on an empty machine: if a step
# fails, do that step by hand, go on, and correct this script when you know why.
VER=6000.3.27f1
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
export PATH="$HOME/.local/bin:$PATH"
say() { echo; echo "== $*"; }
todo=()

say "1. Packages: a virtual screen (xvfb), zip, software GL"
if command -v xvfb-run >/dev/null && command -v zip >/dev/null; then echo "present"
else apt-get update -qq && apt-get install -y -qq xvfb zip libgl1 libgl1-mesa-dri
fi

say "2. Unity's command-line tool (~/.local/bin/unity)"
if ! command -v unity >/dev/null; then
	tmp="$(mktemp -d)"
	curl -fsSL -o "$tmp/install.sh" https://public-cdn.cloud.unity3d.com/hub/prod/cli/install.sh && bash "$tmp/install.sh"
fi
unity --version || todo+=("Install Unity's command-line tool (step 2 failed).")

say "3. The editor $VER with Windows and Android build support (about 16 GB on disk)"
if [ -x "$HOME/Unity/Hub/Editor/$VER/Editor/Unity" ]; then echo "present"
else unity install "$VER" -m windows-mono android --cm --accept-eula --yes
fi
[ -x "$HOME/Unity/Hub/Editor/$VER/Editor/Unity" ] || todo+=("Install the editor: unity install $VER -m windows-mono android --cm --accept-eula --yes")
unity install-modules -e "$VER" --list 2>/dev/null | grep -i "	Installed	" | cut -f2

say "4. The licence"
if unity license 2>/dev/null | grep -qi "Unity Personal\|Unity Pro"; then echo "active"
else todo+=("The licence: run 'unity auth login' and give Albert the link it prints (he signs in with his Unity account); then 'unity license activate --personal'.")
fi

say "5. Gradle, for the Android build (a mirror of Maven Central; this machine's HTTPS proxy)"
mkdir -p "$HOME/.gradle/init.d"
[ -f "$HOME/.gradle/init.d/maven-mirror.gradle" ] || cp "$REPO/tools/unity/gradle/maven-mirror.gradle" "$HOME/.gradle/init.d/"
if [ -f "$HOME/.gradle/gradle.properties" ]; then echo "~/.gradle/gradle.properties is there"
elif [ -n "${HTTPS_PROXY:-}" ]; then
	hp="${HTTPS_PROXY#*://}"; hp="${hp##*@}"; hp="${hp%%/*}"
	{
		echo "# This machine's HTTPS proxy and the trust store holding its CA. Unity starts Gradle"
		echo "# without JAVA_TOOL_OPTIONS, so Gradle gets them here. (Written by tools/unity/setup.sh.)"
		echo "systemProp.javax.net.ssl.trustStore=/etc/ssl/certs/java/cacerts"
		echo "systemProp.javax.net.ssl.trustStoreType=JKS"
		echo "systemProp.https.proxyHost=${hp%%:*}"
		echo "systemProp.https.proxyPort=${hp##*:}"
		echo "systemProp.http.nonProxyHosts=localhost|127.0.0.1|::1"
	} > "$HOME/.gradle/gradle.properties"
	echo "wrote ~/.gradle/gradle.properties for the proxy at $hp"
	todo+=("If the first Android build can't download: the proxy's CA must be in /etc/ssl/certs/java/cacerts (see /root/.ccr/README.md, and 'The Android APK' in unity/README.md).")
else echo "no HTTPS proxy here: nothing to write"
fi

say "6. Blender (only to rebuild the room's model) and Python's numpy and pillow (for the tools)"
if command -v blender >/dev/null; then blender --version | head -1
else todo+=("Blender, only if the room changes: unpack https://download.blender.org/release/Blender4.5/blender-4.5.15-linux-x64.tar.xz into /opt/blender and link /usr/local/bin/blender to its 'blender'.")
fi
python3 -c "import numpy, PIL" 2>/dev/null && echo "numpy and pillow present" || pip install -q numpy pillow

say "7. The Android signing key"
if [ -f "$HOME/.android/debug.keystore" ]; then echo "~/.android/debug.keystore is there: APKs install over the ones made on this machine"
else todo+=("This machine has no ~/.android/debug.keystore: Unity makes a new one at the first Android build, and an APK signed with it will NOT install over one made on another machine. Tell Albert to uninstall 'Simples 3D' from the tablet first (its saved game goes with it).")
fi

say "What is left"
if [ ${#todo[@]} -eq 0 ]; then echo "Nothing. Next: tools/unity/build.sh (the first run imports the whole project: 10 to 20 minutes)."
else
	for t in "${todo[@]}"; do echo " - $t"; done
	echo "Then: tools/unity/build.sh (the first run imports the whole project: 10 to 20 minutes)."
fi
