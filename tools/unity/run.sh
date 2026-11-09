#!/bin/bash
# Run one of the player's test modes on the Linux build and print what it logged.
#   tools/unity/run.sh nightdemo            a bot plays the nights (the whole game loop)
#   tools/unity/run.sh inputprobe           keyboard, mouse and touch events through the real input paths
#   tools/unity/run.sh stationdemo [-only Decoction]   harvest, the six stations, the cauldron
#   tools/unity/run.sh tabledemo | tour
# Screenshots go to unity/Builds/test/<mode>/, the log to <mode>/player.log. Software GL is slow:
# allow 5 to 12 minutes. SIZE=1600x1000 for bigger pictures (slower); SECS=900 to allow longer.
. "$(dirname "$0")/common.sh"
mode="${1:?which mode?}"; shift
size="${SIZE:-960x600}"; w="${size%x*}"; h="${size#*x}"
dir="$OUT/$mode"; mkdir -p "$dir"; rm -f "$dir"/*.png "$dir/player.log"
SIMPLES_SAVE="$dir/save.json" player "${SECS:-720}" "$w" "$h" "-$mode" "$dir/shot" "$@" -logFile "$dir/player.log"
grep -n "Exception\|NullReference" "$dir/player.log" | head
tag="$(echo "$mode" | sed 's/demo$/Demo/; s/^./\U&/; s/probe$/Probe/')"
grep -i "^$mode\|^${tag}:" "$dir/player.log" | cut -c1-260
ls "$dir"/*.png 2>/dev/null | wc -l | xargs echo "screenshots:"
