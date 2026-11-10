# Simples in 3D: the Unity project

The game: a first-person herbalist's house in deep winter, printed as a linocut
on cream paper. By night people knock at the door; you cut plants, work them at
six stations, plan a brew on the brass Alchemy Table, cook it in the cauldron,
and hand one bottle through the hatch. Outdoors is cut in indigo, the house in
bistre, flames in amber, and only plants, potions and the Table's metals in
colour.

Start with the repo's `CLAUDE.md` (setup, commands, code map, gotchas). What the
game is: `docs/DIRECTION.md`. What to build next: `docs/ROADMAP.md`. This file
keeps the details of how the look is made, the builds, and the Android notes.

## Builds given to Albert

| Build | Date | What it is |
| --- | --- | --- |
| Look test 0.1 to 0.3 | 25 to 26 Oct 2026 | A walkable corner of the Lab in the print look. Bistre chosen as the house ink. |
| 0.4-prototype | 29 Oct 2026 | The bigger Lab; six plants, six path minigames, the Alchemy Table, the cauldron, a bottle. |
| 0.5 and 0.5.1-witchs-night | 10 Nov 2026 | The game: five nights of callers at the door, the candle, dawn's notes, silver and goodwill, E.W.'s book, proofs and incense, portraits, sound. 0.5.1 adds: a clean house on "begin again", chalk marks, callers walking up the lane, incense smoke, a third cutting on the first night. |
| 0.5.2-witchs-night | 10 Nov 2026 | The first of the three that can be played: 0.5 and 0.5.1 drew their buttons with `GUI.Button`, which gets no input in a built player here. Buttons and scrolling now read the Input System (`Ui.Button`, `Ui.BeginScroll`); the bot clicks and taps real buttons. |
| 0.5.3-witchs-night | 10 Nov 2026 | The night bot presses the real buttons of a night. A double click can't hand a bottle over; the pause page says how to move. |
| 0.6-craft | 11 Nov 2026 | "The Craft", after Iron Nest: the garden (vigour, watering, seeds, ash, greenfly), machines read by eye (no bars), the cauldron worked by hand, E.W.'s first lesson, and the stations, plants, bottles, Table and cauldron tools modelled in Blender. Leaner code (one look-ray, 7 shadow maps instead of 18). |

For a new build: bump `bundleVersion` (twice) and `bundleVersionCode` in
`Assets/Simples/Editor/BuildPlayer.cs`, run `tools/unity/release.sh <version>`,
and add a row here.

- **Unity 6000.3.27f1 LTS** with URP 17.3 and the Input System.
- Modules: Linux (for testing here), Windows and Android build support.

## How the look is made

1. **Blender builds the room** (`tools/blender/unity/lab_room.py`, using
   `unity_export.py`; the first look test's corner is `lab_corner.py`). It bends every line a little ("crookify") and bakes
   each surface's grey tone, class (wood, plaster, stone...) and grain
   direction into vertex colours and a UV map. A second UV map flags what is
   outside the house: snow, pines and anything built inside
   `with U.outdoors():`. It exports
   `Assets/Simples/Models/LabRoom.fbx` with marker empties for the
   lights, the spawn point, the cauldron, the Table, the six stations and
   the six plants:
   ```bash
   LAB_PREVIEW=preview.png xvfb-run -a blender -b --factory-startup --python tools/blender/unity/lab_room.py -- unity/Assets/Simples/Models/LabRoom.fbx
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
   renderer settings, lights, invisible walls, the player and the sky, and
   at their markers the things worked in code (the Table, the cauldron, the
   stations, the plants). It writes `Assets/Scenes/Lab.unity`. Rerun it
   after a new export or a change to what it places (menu *Simples*, or the
   command below).

## The prototype's code (`Assets/Simples/Scripts/Alchemy`)

- `AlchemyData`: the rules (plants, paths, the 25 × 25 map, regions,
  potions), loaded from `Assets/Simples/Data/*.json`.
- `MeshKit`: builds meshes in code with the data the print shaders read.
- `AlchemyTable` and `TableView`: the brass Table, its tokens, compass,
  nails and threads, and using it.
- `Workplace`: a place you walk up to and use (E, click or tap); `Station`
  is a path's station, and `Calcination` ... `Sublimation` are its six
  minigames (`HearthStation` places their view). `CauldronGame` brews.
- `Plant` (harvest into the `Pouch`), `PouchHud`, `Bottle`, `Brew` (the
  glowing surface and bubbles), `WorkplaceRig` (on the player).
- One MonoBehaviour per file, named as its class: Unity needs that to save
  it in a scene, and a mismatch shows only as a "corrupted" scene in the
  player.
- Test demos, run on a player build: `-stationdemo <prefix>` (the whole
  loop, by bot; `-only <path|Cauldron>` for one), `-inputprobe <prefix>`
  (a round played through keyboard and mouse events, logging "InputProbe:
  ok" or "FAILED" per check), `-tabledemo <prefix>`, `-tour <prefix>`.
  `-testkeys` puts the player in front of things with F1 to F6.
- The invisible walls are on the Ignore Raycast layer: they stop the walker
  but not the eye, so what you look at, click or tap is behind them.

## Commands

The everyday ones are scripts: `tools/unity/build.sh` (scene and Linux test
player), `tools/unity/run.sh <nightdemo|inputprobe|stationdemo|tabledemo|tour>`
(a test mode, with its log and screenshots in `unity/Builds/test/<mode>/`),
`tools/unity/release.sh <version>` (tests, Windows zip, Android APK). What they
run underneath:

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
# Android build -> unity/Builds/Android/Simples-Prototype.apk
$UE -batchmode -force-glcore -buildTarget Android -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Android -logFile android.log
# Linux build, for testing the player here; -autocapture takes one screenshot and quits
$UE -batchmode -force-glcore -projectPath unity -executeMethod Simples.EditorTools.BuildPlayer.Linux -logFile linux.log
unity/Builds/Linux/Simples.x86_64 -force-glcore -screen-fullscreen 0 -screen-width 1600 -screen-height 1000 -autocapture shot.png
# the whole loop played by bot, with screenshots demo_*.png (about 8 minutes in software GL)
unity/Builds/Linux/Simples.x86_64 -force-glcore -screen-fullscreen 0 -screen-width 1600 -screen-height 1000 -stationdemo demo -logFile player.log
```

- `unity/Builds/` is ignored by git.
- When testing input in the Linux player under xvfb, the window never gets
  focus, so the Input System switches the keyboard and mouse off at the
  start. Setting `InputSystem.settings.backgroundBehavior` to `IgnoreFocus`
  later doesn't switch them back on: enable them too
  (`TestKeys.ListenWithoutFocus`). Fake X input (XTest) still didn't reach
  the game without a window manager; feeding events into the Input System
  does (`InputProbe`).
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

- The house ink is bistre (chosen 25 October 2026; `PrintGlobals.inkInside`).
- `Capture.Run -palettes "name=#indoor,#outdoor;..."` renders every pose in
  each palette (`shot_name_0.png` ...). The study that chose bistre is in
  `art/ink_study/`.

## The Android APK

- Package `org.karoteno.simples3d`. It differs from the Godot game's
  `org.karoteno.simples`, so both install side by side.
- Signed with Unity's debug key; no release keystore yet.
- IL2CPP, ARM64, landscape.
- Controls:
  - A Bluetooth keyboard and mouse work as on PC.
  - On the touch screen, a finger on the left half walks (like a stick,
    from where it landed) and a finger on the right half looks. Tap a
    thing to use it. In the minigames a finger is the hand (Sublimation
    takes one on each half of the screen); the cauldron has pads to hold.
- `MobileResolution` draws about 1080 lines and lets the screen scale up,
  so the carved lines keep their PC size on a sharp tablet screen.
