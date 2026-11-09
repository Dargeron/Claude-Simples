# Shared by the scripts in tools/unity. Source it: . "$(dirname "$0")/common.sh"
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
UE="${UNITY_EDITOR:-$HOME/Unity/Hub/Editor/6000.3.27f1/Editor/Unity}"
OUT="${SIMPLES_OUT:-$REPO/unity/Builds/test}"      # logs and screenshots (unity/Builds is ignored by git)
PLAYER="$REPO/unity/Builds/Linux/Simples.x86_64"
mkdir -p "$OUT"

# run an editor method headless; $1 = method (e.g. LabSceneBuilder.Build), $2 = log name, rest = extra args
editor() {
	local method="$1" log="$2"; shift 2
	xvfb-run -a -s "-screen 0 1920x1200x24" "$UE" -batchmode -force-glcore -projectPath "$REPO/unity" \
		-executeMethod "Simples.EditorTools.$method" -logFile "$OUT/$log.log" "$@" > /dev/null 2>&1
}

# print the compile and shader errors of a log, if any
errors() { grep -n "error CS\|Shader error\|Exception\|Error building" "$OUT/$1.log" | head -${2:-25}; }

# run the Linux player under a virtual screen; $1 = seconds allowed, $2 = width, $3 = height, rest = its arguments
player() {
	local secs="$1" w="$2" h="$3"; shift 3
	timeout "$secs" xvfb-run -a -s "-screen 0 ${w}x${h}x24" "$PLAYER" -force-glcore -screen-fullscreen 0 \
		-screen-width "$w" -screen-height "$h" "$@" > /dev/null 2>&1
}
