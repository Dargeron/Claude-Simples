#!/bin/bash
# Rebuild the Lab scene from the model and the code, then the Linux test player.
#   tools/unity/build.sh          about 3 minutes; prints BUILD OK, or the errors
. "$(dirname "$0")/common.sh"
editor LabSceneBuilder.Build scene
grep -q "LabSceneBuilder: built" "$OUT/scene.log" || { echo "SCENE FAILED (see $OUT/scene.log)"; errors scene; exit 1; }
editor BuildPlayer.Linux linux
grep -q "Build Finished, Result: Success" "$OUT/linux.log" || { echo "BUILD FAILED (see $OUT/linux.log)"; errors linux; exit 1; }
# the Linux build switches runInBackground on in the project settings; don't leave that for git
git -C "$REPO" checkout -q unity/ProjectSettings/ProjectSettings.asset 2>/dev/null
echo "BUILD OK"
