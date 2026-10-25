# Simples in 3D: the Unity project

The first-person 3D version of Simples, starting with a look test: a walkable
corner of the Lab printed as a linocut on cream paper. Outdoors is cut in
indigo, the house in its own ink (still being chosen: see "Trying inks"),
flames in amber, and only plants and potions in full colour. The design is in
`docs/LAB_DESIGN.md`. The Godot game in `game/` stays as the reference for
the systems.

- **Unity 6000.3.27f1 LTS** with URP 17.3 and the Input System.
- Modules: Linux (for testing here), Windows and Android build support.

## How the look is made

1. **Blender builds the room** (`tools/blender/unity/lab_corner.py`, using
   `unity_export.py`). It bends every line a little ("crookify") and bakes
   each surface's grey tone, class (wood, plaster, stone...) and grain
   direction into vertex colours and a UV map. A second UV map flags what is
   outside the house: snow, pines and anything built inside
   `with U.outdoors():`. It exports
   `Assets/Simples/Models/LabCorner.fbx` with marker empties for the
   lights and the spawn point:
   ```bash
   LAB_PREVIEW=preview.png blender -b --factory-startup --python tools/blender/unity/lab_corner.py -- unity/Assets/Simples/Models/LabCorner.fbx
   ```
2. **The print shaders** (`Assets/Simples/Shaders`) turn lit tone into
   paper, carved lines or solid ink. `PrintPost` adds the key lines, a
   faint paper tooth and the vignette as a URP full-screen pass. The palette
   and tone settings live on `PrintGlobals` (the "Print" object in the scene).
   - Every mark that belongs to a surface (lines, gouges, specks, streaks) is
     computed in that surface's own coordinates, so it moves with the
     surface. Never put such marks in `PrintPost`: anything in screen space
     stays still while the world moves, as if seen through the wall.
   - The outside flag goes into the alpha of URP's normals texture, so
     `PrintPost` draws each outline in the right ink. The sky never writes
     there and keeps the cleared alpha of 1, which also means outside.
3. **`LabSceneBuilder` builds the scene** from the model: materials,
   renderer settings, lights, invisible walls, the player and the sky. It
   writes `Assets/Scenes/LabCorner.unity`. Rerun it after a new export
   (menu *Simples*, or the command below).

## Commands

Run with no display under `xvfb-run -a -s "-screen 0 1920x1200x24"`; `UE`
is the editor binary (`~/Unity/Hub/Editor/6000.3.27f1/Editor/Unity`).

```bash
# rebuild the scene
$UE -batchmode -force-glcore -projectPath unity -executeMethod Simples.EditorTools.LabSceneBuilder.Build -logFile scene.log
# screenshots from poses (x,y,z,yaw,pitch)
$UE -batchmode -force-glcore -projectPath unity -executeMethod Simples.EditorTools.Capture.Run \
    -scene Assets/Scenes/LabCorner.unity -out shot.png -poses "-0.95,1.6,1.05,145,10"
# Windows build -> unity/Builds/Windows/Simples.exe
$UE -batchmode -force-glcore -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Windows -logFile win.log
# Android build -> unity/Builds/Android/Simples-LookTest.apk
$UE -batchmode -force-glcore -buildTarget Android -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Android -logFile android.log
# Linux build, for testing the player here; -autocapture takes one screenshot and quits
$UE -batchmode -force-glcore -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Linux -logFile linux.log
unity/Builds/Linux/Simples.x86_64 -force-glcore -screen-fullscreen 0 -screen-width 1600 -screen-height 1000 -autocapture shot.png
```

- `unity/Builds/` is ignored by git.
- When testing input in the Linux player under xvfb, the window never gets
  focus. Set `InputSystem.settings.backgroundBehavior` to `IgnoreFocus`, or
  the Input System drops every event.
- The Android build fetches the Android Gradle plugin and its libraries the
  first time. In a cloud container behind an HTTPS proxy:
  - Unity starts Gradle without `JAVA_TOOL_OPTIONS`. Put the proxy and the
    trust store holding the proxy's CA in `~/.gradle/gradle.properties` as
    `systemProp.https.proxyHost`/`proxyPort` and
    `systemProp.javax.net.ssl.trustStore`/`trustStoreType`. Take the values
    from the proxy status (see `/root/.ccr/README.md`).
  - Maven Central may answer Gradle's bursts with 429 Too Many Requests.
  - The fix is a user-level init script, `~/.gradle/init.d/maven-mirror.gradle`.
    In `beforeSettings` it adds `google()` and Google's Maven Central mirror
    (`https://maven-central.storage-download.googleapis.com/maven2`) ahead
    of the project's repositories, for both `pluginManagement` and
    `dependencyResolutionManagement`.
- To free disk, the Android module's `Variations/mono` and
  `Variations/il2cpp/Development` folders may have been deleted. Repair them
  with `unity install-modules -e 6000.3.27f1 -m android --reinstall` before
  a Mono or development build.

## Trying inks

- In the game, **I** (or a three-finger tap) cycles the house's ink
  through the candidates in `InkTrial`; `-ink <n>` starts on candidate n.
- `Capture.Run -palettes "name=#indoor,#outdoor;..."` renders every pose in
  each palette (`shot_name_0.png` ...). The first study is in
  `art/ink_study/`.

## The Android APK

- Package `org.karoteno.simples3d`. It differs from the Godot game's
  `org.karoteno.simples`, so both install side by side.
- Signed with Unity's debug key; no release keystore yet.
- IL2CPP, ARM64, landscape.
- Controls:
  - A Bluetooth keyboard and mouse work as on PC.
  - On the touch screen, a finger on the left half walks (like a stick,
    from where it landed) and a finger on the right half looks.
- `MobileResolution` draws about 1080 lines and lets the screen scale up,
  so the carved lines keep their PC size on a sharp tablet screen.
