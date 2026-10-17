#!/bin/bash
# Runs Godot test scripts (game/tests/<name>.gd) under a virtual display, in two
# parallel lanes, each with its own save file. With no arguments it runs the
# regression list in tools/regression_tests.txt.
#
#   tools/run_tests.sh                 # the whole regression list
#   tools/run_tests.sh skim_test       # one or more named tests
#
# Logs go to test-results/<name>.log. A test passes when its log ends with
# "exit 0" and contains no "SCRIPT ERROR". A summary is printed at the end.
# Needs: godot 4.7.x on PATH, xvfb-run. The full list takes ~15-20 min on 2 cores.
set -u
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
R="$ROOT/test-results"
mkdir -p "$R"; rm -f "$R"/*.log
if [ $# -eq 0 ]; then
  mapfile -t TESTS < <(grep -v '^\s*$' "$ROOT/tools/regression_tests.txt")
else
  TESTS=("$@")
fi
lane() {
  local id=$1; shift
  for t in "$@"; do
    ( cd "$ROOT/game" && SIMPLES_SAVE=/tmp/simples_lane$id.save timeout 600 \
      xvfb-run -a -s "-screen 0 1920x1200x24" godot --rendering-driver opengl3 \
      --resolution 1920x1200 -s "res://tests/$t.gd" ) > "$R/$t.log" 2>&1
    echo "exit $?" >> "$R/$t.log"
  done
}
A=(); B=(); i=0
for t in "${TESTS[@]}"; do if [ $((i % 2)) -eq 0 ]; then A+=("$t"); else B+=("$t"); fi; i=$((i+1)); done
lane 1 "${A[@]}" &
[ ${#B[@]} -gt 0 ] && lane 2 "${B[@]}" &
wait
fail=0
for t in "${TESTS[@]}"; do
  f="$R/$t.log"; last=$(tail -1 "$f"); errs=$(grep -c 'SCRIPT ERROR' "$f")
  if [ "$last" != "exit 0" ] || [ "$errs" != "0" ]; then echo "FAIL $t ($last, $errs script errors)"; fail=1; fi
done
[ $fail -eq 0 ] && echo "ALL ${#TESTS[@]} PASSED"
exit $fail
