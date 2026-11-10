# CLAUDE.md: working on Simples

Read this first. Then, in order: `docs/STATUS.md` (where things stand), `docs/DIRECTION.md` (what the game is), `docs/ROADMAP.md` (what to do next).

## What this is

**Simples** is a first-person 3D game for PC and Android, built in Unity: "Papers, Please as a village herbalist". You are a valley's new herbalist in deep winter. By night people knock at your door and name a trouble. You cut plants, work them at six stations, plan a brew on the brass Alchemy Table, cook it in the cauldron, and hand one bottle through the hatch, or shut the door. At dawn a note tells you what your answer did. The world is printed as a linocut: bistre ink indoors, navy outdoors, amber for flame, colour only for living things and magic.

Albert (the owner) installs builds by hand on a Windows PC and an Android tablet. He directs; Claude builds.

There are two games in this repo:
- **`unity/`: the game.** All new work goes here. Current build: 0.5.3, "The Witch's Night".
- **`game/`: the earlier 2D game in Godot** (0.41, last released October 2026). It is kept as a reference for ideas and for its synthesised sounds. Don't develop it unless Albert asks. Its notes are at the end of this file.

### Design rules (keep them)

- **A bottle is an answer to a story.** Callers name a trouble, never a potion. Each has several good answers and no right one; every other bottle still does something.
- **Nothing is timed.** The night candle burns only when the player works. No real-time pressure anywhere.
- **Hidden state is never a number.** Goodwill and reputation show only in how the valley treats you. Silver is the one number.
- **The Table records what was made, never what it did.** Knowledge of people and consequences lives in the player's head, and survives the torches.
- **The player never leaves the house.** The valley exists in what callers say.
- **Writing:** Ursula K. Le Guin's quiet with Papers, Please's sting. Plain words, past tense, the last sentence turns. Never give the herbalist a gender, age or face; people call them "simpler". `docs/WRITING_CALLERS.md` is the guide.
- **The look:** two inks and paper. Amber only for flame. Don't add greys, gradients or screen-space marks.
- **The craft is read from the apparatus, after Iron Nest.** No gauges or bars on the screen for the stations, the cauldron or the garden: a glow, bubbles, steam, a pendulum, the soil's darkness, a brew that shines. Words on screen may say how to play, never how it is going. (`docs/DIRECTION.md`, "The craft".)
- **Ask Albert** before: adding a room, changing a design rule, softening or cutting a dark ending, changing the potions' names or squares.

## Repo layout

```
unity/                      the Unity project (6000.3.27f1, URP, Input System)
  Assets/Simples/
    Scripts/Night/          the game round the room: nights, callers, the door, candle, book, HUD, sounds, look of panels
    Scripts/Alchemy/        the alchemy: data, Table, stations and their minigames, cauldron, plants, bottles; test bots
    Scripts/                walker, print globals, hint
    Editor/                 LabSceneBuilder (builds the scene), BuildPlayer, Capture
    Shaders/                the print shaders
    Data/                   plants.json, potions.json, regions.json, Callers/callers_*.json
    Resources/              Audio (ogg), Fonts (IM Fell English), Portraits (callers' woodcuts), Title.png
    Models/                 LabRoom.fbx (made by tools/blender/unity/lab_room.py)
    Resources/Models/       Apparatus.fbx, Plants.fbx (apparatus.py, plants.py): placed by code, kept readable
  Assets/Scenes/Lab.unity   the one scene; never edit it by hand: LabSceneBuilder writes it
  Builds/                   build output and test output (ignored by git)
tools/
  unity/                    setup.sh (a new machine), build.sh, run.sh, release.sh
  alchemy/                  the Table's arithmetic and checks (exact.py, check_grimoire.py, potions.py, ...)
  blender/                  the room (unity/lab_room.py), the apparatus (apparatus.py), the plants (plants.py), bottles (bottles.py); concept renders
  check_callers.py          checks the callers' files
  story_sim.py              plays the story with dice to find holes
  gen.py                    image generation (Vertex AI); sfx*.py, music.py: sound synthesis
docs/                       DIRECTION, ROADMAP, STATUS, WRITING_CALLERS, CHAPTER_TWO (a proposal), ALCHEMY, REGIONS, MINIGAMES, ...
art/                        art sources and screenshots (not used at runtime)
game/                       the Godot 2D game (reference)
```

## Setup

**On a new machine, run `tools/unity/setup.sh` first.** It installs what is missing (Unity's command-line tool, the editor, Windows and Android build support, the Gradle settings) and lists what a person must still do. The cloud container that built 0.1 to 0.5.3 does not last: expect to start from an empty one. The script was written from what was done by hand there and has not been run from nothing, so read what it prints.

- **Unity 6000.3.27f1** at `~/Unity/Hub/Editor/6000.3.27f1/Editor/Unity`, with Linux, Windows and Android build support, installed by Unity's command-line tool (`unity install`, `unity install-modules`). Licence: `unity auth login` (Albert taps the link), then `unity license activate --personal`.
- **`unity/Library` is not in git** (7.7 GB). On a fresh clone the first editor run imports the whole project: 10 to 20 minutes, once.
- **`xvfb-run`** for running the editor and the Linux player with no display.
- **Blender 4.5** (headless) for the room model; **Python 3** with numpy and pillow for tools.
- **Android:** the build is signed with Unity's debug key (`~/.android/debug.keystore`), which is never committed. A new APK only installs over the old one if that key is the same. On a new machine the key is new: tell Albert to uninstall "Simples 3D" from the tablet before installing (its saved game goes with it). The Gradle proxy settings are written by `setup.sh` and explained in `unity/README.md`.
- **Vertex AI** (`tools/gen.py`): `gcloud auth login --no-launch-browser` with its stdin from a FIFO, give Albert the link, feed it the code he pastes back. Unset `CLOUDSDK_AUTH_ACCESS_TOKEN` first.

## Build and test

```bash
tools/unity/build.sh                 # rebuild the scene and the Linux test player (about 4 minutes): BUILD OK, or the errors
tools/unity/run.sh nightdemo         # a bot plays the whole game's shape, pressing the real buttons of a night, the garden and the lesson: about 55 checks, screenshots
tools/unity/run.sh inputprobe        # keyboard, mouse and touch events through the real input paths, buttons clicked where they are drawn, the can and greenfly by held keys: about 45 checks
tools/unity/run.sh stationdemo       # harvest, the six stations, the cauldron, by bot (screenshots of every station)
tools/unity/run.sh tabledemo         # the Alchemy Table's tools: compass, silk, the crossing
python3 tools/garden_sim.py          # the garden's rules over five nights for careless to careful players
python3 tools/check_callers.py       # the callers' files: format, names, coverage
python3 tools/story_sim.py           # 20,000 random playthroughs of the story: holes, balance
python3 tools/alchemy/check_grimoire.py   # what E.W.'s book claims, against the data
tools/unity/release.sh 0.6           # tests, then Windows zip and Android APK in unity/Builds/
```

- **A change is done when `nightdemo` and `inputprobe` both print "all checks passed".** Output and screenshots go to `unity/Builds/test/<mode>/`. Look at the screenshots for anything visual.
- **The bots:** `NightDemo` plays the nights: it calls the game's own methods to test rules, and clicks the buttons a player must press to get through a night (light the candle, give a bottle, send someone away, buy from the pedlar, snuff the candle, the pages between nights) with a mouse of its own. `InputProbe` feeds keyboard, mouse and touch events into the Input System (it tests that keys, clicks, taps and drags reach things). Both have a `Click("button text")` helper. A feature needs a check in one or both, and a new button needs a real click.
- **The look, quickly:** the editor can render poses without building a player (30 seconds):
  ```bash
  . tools/unity/common.sh
  editor Capture.Run capture -scene Assets/Scenes/Lab.unity -out $OUT/look/v.png -w 960 -h 600 -poses "0,1.6,3.2,180,4"
  ```
  It shows only the model; things built in code at run time (the Table, stations, door) aren't there.
- **Releasing:** bump `bundleVersion` (twice) and `bundleVersionCode` in `Editor/BuildPlayer.cs`, run `tools/unity/release.sh <version>`, give Albert the zip and the APK, add a row to the builds table in `unity/README.md`, update `docs/STATUS.md`.

## Code map (`unity/Assets/Simples/Scripts`)

**Night/** (namespace `Simples`)
- `Game.cs`: `Rules` (every tuning number), `SaveData`, `Game` (state, flags, save and load, the candle).
- `Night.cs`: the game's shape. Phases: Title, Dusk, Night, Dawn, Over, Epilogue, Paused. `BeginNight`, `Answer`, `Buy`, `Sleep` (resolves endings, the tithe, goodwill). It also draws the pages between nights.
- `Callers.cs`: loads `Data/Callers/callers_*.json`; `Callers.For(night)` and `Callers.Match(caller, potion)`.
- `Door.cs`: the hatch (a `Workplace`): the talk, giving a bottle, the pedlar's wares, a cup of Truth, portraits. `CallerFigure.cs` builds the figure in the snow.
- `Candle.cs`, `Grimoire.cs` (the book's pages are in the code), `Hud.cs`, `Ui.cs` (the one place panel styles are made, and where buttons and scrolling read the pointer), `Sfx.cs` and `Ambience.cs`.
- `Lesson.cs`: E.W.'s first lesson (eight steps, paper tags, a card), run once per machine on a new game's first night.
- `NightDemo.cs`: the bot.

**Alchemy/** (namespace `Simples.Alchemy`)
- `AlchemyData.cs`: plants, paths, potions, regions; `Place` (where an Ingredient lies) and `SquareOf`.
- `AlchemyTable.cs` and `TableView.cs`: the brass Table: tokens, proofs, compass, nails, threads, enamel, hints, incense; and using it.
- `Workplace.cs`: anything you walk up to and use (E, click or tap; Esc leaves). `Station.cs` is a path's station; `Calcination.cs` to `Sublimation.cs` are the six minigames; `CauldronGame.cs` brews (bellows, token tray, brass mirror, sand-glass, bottling).
- `Look.cs`: what the player looks at and taps, worked out once a frame for everything. Anything new that can be used asks `Look.At(this, reach)` / `Look.Used(this, reach)`; never cast your own ray each frame.
- The garden: `Garden.cs` (the rules: vigour, wetness, likings, growth at dawn, seed, ash), `Pot.cs` (a pot: cut, sow, take seed, water), `WateringCan.cs` (the can and the bucket), `PlantShapes.cs` (the plants' meshes, Blender or code-built).
- `ApparatusKit.cs`: loads modelled pieces from `Resources/Models/Apparatus` by name and hinges moving parts; `Fx.cs`: pooled steam, smoke, sparks, splashes, glints, struck tokens.
- `Bottles.cs` (the shelf's list) and `Bottle.cs`, `Brew.cs` (the brew's surface, its heat and shine), `MeshKit.cs` (builds meshes in code with what the print shaders need).
- `StationDemo.cs`, `InputProbe.cs`, `TableDemo.cs`, `Tour.cs`, `TestKeys.cs`: test bots and aids.

**The scene** is written by `Editor/LabSceneBuilder.cs` from `Models/LabRoom.fbx`: it places lights, walls, the player, and every code-built thing at a marker exported from Blender (`Door`, `Candle`, `Lectern`, `Table`, `Cauldron`, `Station_*`, `Plant_*`). To move something, change the marker in `tools/blender/unity/lab_room.py`, re-export, rebuild.

## Content

- **Callers:** `Data/Callers/callers_*.json`. One file per thread; the game reads them all. Format and voice: `docs/WRITING_CALLERS.md`. After any change: `python3 tools/check_callers.py && python3 tools/story_sim.py`.
- **What callers say under Truth:** `callers_truths.json`. **News and the epilogue:** `callers_news.json`. **The pedlar:** `callers_pedlar.json`.
- **Portraits:** `Resources/Portraits/<caller id>.png` (or the id's first word: `agnes.png` serves `agnes_widow`). 384 × 512, exactly two colours (ink `#36271D`, paper `#F1EAD9`). How they were made, and how to make more: `tools/portraits/README.md`; the raw pictures and a contact sheet are in `art/portraits/`.
- **The book:** `Grimoire.Pages`. Its recipes and squares are listed again in `tools/alchemy/check_grimoire.py`: change both together.
- **Potions and squares:** `Data/potions.json`, written by `tools/alchemy/potions.py`. Don't move a potion without Albert.

## Gotchas (each one cost real time)

- **One MonoBehaviour per file, named as its class.** Otherwise the scene saves a broken reference and the player dies with "level0 is corrupted".
- **Never edit scripts or assets while a build runs.** Each editor step compiles what is on disk when it starts.
- **Only one editor at a time** on the project. `build.sh`, `release.sh` and `Capture.Run` can't overlap.
- **A point on a line between two squares belongs to the lower square.** One brew in twenty lands exactly on a line. `AlchemyData.SquareOf` and `tools/alchemy/exact.py` agree on this; never compute a square another way.
- **The invisible walls are on the Ignore Raycast layer.** They stop the walker, not the eye. A new blocker on the default layer will make the thing behind it unusable (this hid the cauldron once).
- **The flame shader prints faces seen square-on as bare paper.** A flat lit window disappears; make lights round.
- **IMGUI gets no input in a built player** here, because only the Input System package is active: `GUI.Button`, `GUI.Toggle`, `GUILayout.Button` and `GUI.BeginScrollView` draw and never fire. Never use them. Use `Ui.Button(rect, text)` (or a `Workplace`'s `Button`) and `Ui.BeginScroll` / `Ui.EndScroll`, which read the mouse and fingers from the Input System. Lay panels out by hand with `Rect`s; don't use `GUILayout`.
- **A bot that calls a method proves the method, not the button.** 0.5 and 0.5.1 went out with every button drawn by `GUI.Button`, which by Unity's own manual cannot fire in such a player; the bots passed because they called what the buttons call. Both bots now click and tap buttons where they are drawn (`Click("Step back")`, through `Ui.Drawn`). A new panel needs one such click.
- **Surface classes 6, 7 and 15 (snow, pine, sky) print in the outdoor navy.** Never use them for anything indoors (`MeshKit.Ink(tone, cls)`, `tag(...)` in Blender). Soil is 5 (floor), paper 2 or 14. The class list is at the top of `tools/blender/concepts/house_kit.py`.
- **Models placed by code go in `Resources/Models/`**, where `ModelImport` keeps them readable (the game repaints their vertex colours). Pieces are found by name (`<Piece>__<Kind>`, `<Piece>__Anchor_<What>`); the contract is in each Blender script's docstring and `art/staging/<thing>/README.md`.
- **Models fitted to the room:** the cauldron's tool brackets were fitted to the current `LabRoom.fbx`. Until 10 November every room export bent differently (`noise_vector` varies per run); `unity_export.warp` is now stable, so the next export will bend the room once more, then stay. After re-exporting the room, look at the cauldron's tools and the stations' heights in the bots' screenshots.
- **The walker can be nudged** by the colliders it stands against after `Face` or `TestKeys.GoTo`. A bot that aims at something small should `Face` again from where the body ended up (see `InputProbe`).
- **Never make a `GUIStyle` in `OnGUI`** (it runs several times a frame); add a variant to `Ui.Begin`. Every `OnGUI` behaviour sets `useGUILayout = false`.
- **IMGUI rich text** knows `<b>`, `<i>` and `<size=N>` in pixels only. Call `Ui.Begin()` first in every `OnGUI` and use `Ui`'s styles.
- **Statics survive a scene reload** ("wake at the last dusk" reloads the scene). Reset them in `Workplace.Forget` or re-init them in `Start`, as `Bottles.Init` does.
- **`JsonUtility`** leaves missing arrays null: check before looping. It can't read a bare list or a dictionary.
- **Software GL is slow** here (1 to 10 frames a second). Bots must wait on game time, and a perfect-timing bot needs a wide window.
- **Under xvfb the Input System switches devices off** at start: `TestKeys.ListenWithoutFocus` switches them on. Fake X input doesn't reach the game; `InputProbe` feeds the Input System directly.
- **Disk is tight** (about 2 GB free on the machine that built 0.5). `unity/Library` is 7.7 GB and must stay. Delete `unity/Builds/*/*DoNotShip*` and old zips first.
- **The container can restart.** Commit and push after every finished step. Background agents and builds die with it; files don't.
- **`git checkout unity/ProjectSettings/ProjectSettings.asset`** after a Linux build if it shows as changed (the build flips `runInBackground`); `build.sh` does this.

## Art and audio

- **The room:** `tools/blender/unity/lab_room.py` builds, bends and bakes it, then exports the FBX:
  ```bash
  xvfb-run -a blender -b --factory-startup --python tools/blender/unity/lab_room.py -- unity/Assets/Simples/Models/LabRoom.fbx
  ```
- **Things that move or are worked** are built in code with `MeshKit` (see `Candle.cs` for a small example). `MeshKit.Ink(tone, class)` paints ink surfaces; `.Outside()` prints them in the night's navy.
- **Tone:** `PrintGlobals` (exposure 2.0, paper above 0.45). Try settings with `Capture.Run -tones "name=exposure,paperAbove"`.
- **Images:** `python3 tools/gen.py out.png <aspect> <size> '<prompt>' [ref.png ...]` (Vertex AI). For the game's look, ask for a linocut in the exact inks, then reduce to those colours by threshold.
- **Sounds:** synthesised by `python3 tools/sfxN.py <out dir>` (needs `tools/sfx.py` beside it); the set used is copied to `unity/Assets/Simples/Resources/Audio`. Play with `Sfx.Play("name")`.

## Working with Albert

- **Every playable step ends as a build he can install,** with a short summary: what's new, what to try, what isn't tested.
- **Say what was not tested on real hardware.** Nothing here has speakers, a GPU or a touch screen.
- **Decisions he hasn't made:** make them, write them under "For Albert to confirm" in `docs/DIRECTION.md`, go on.
- **Secrets:** never commit keystores, passwords, tokens or cloud credentials. An old GitHub token was once pasted into chat; it must never be used.

## The Godot 2D game (`game/`, reference only)

- Godot 4.7.2; open `game/` in the editor. Design and build log: `docs/DESIGN.md`. Its status is the lower half of `docs/STATUS.md`.
- Run: `cd game && godot --headless --import && godot --path .`
- Tests: `tools/run_tests.sh` (15 to 20 minutes); one test: `cd game && SIMPLES_SAVE=/tmp/x.save xvfb-run -a -s "-screen 0 1920x1200x24" godot --rendering-driver opengl3 --resolution 1920x1200 -s res://tests/skim_test.gd`
- APK: bump `version/code` and `version/name` in `game/export_presets.cfg`, then `godot --headless --export-release "Android" ../build/simples-0.42.apk`. The release keystore is not in the repo; Albert has it (package `org.karoteno.simples`).
- Worth stealing from it: plant genomes and lookalike twins (`game/scripts/genome.gd`), hand-written labels and notes (`paper.gd`), the cat, weather and seasons, the sound synthesis.
