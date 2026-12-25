# CLAUDE.md: working on Simples

Read this first, then `docs/STATUS.md` for where things stand and what to do next.

## The official game is `web/` (since 25 December 2026)

Albert chose the three.js web game as the official, published one. It is separate from the Godot game that the rest of this file describes, and from the Unity game on branch `ccr-a95229d6-0ms1go`.

- **`web/` is the built game, not its source.** It was copied, checksums matching, from Albert's "Simples" artifact of 24 December 2026. `game.js` is a minified bundle with three.js inside. The original source has not been found; ask Albert before rewriting or hand-editing the bundle.
- **Run it:** `python3 -m http.server -d web`, then open `http://localhost:8000`. It doesn't work from `file://`.
- **It ships as a Windows game, not a browser game** (Albert, 25 December 2026). `tools/windows/build.sh` makes `build/Simples-Setup.exe`: the game in its own Electron window, with an installer.
  - `main.cjs` is the window. `preload.cjs` adds Quit to the game's menus and makes "Full screen" act on the window, without touching `game.js`.
  - `test.cjs` starts the real app and uses its menus. Installs go to `%LOCALAPPDATA%\Programs\Simples`, saves to `%APPDATA%\Simples`.
- **Publish:** change `web/VERSION` (three numbers, like 2026.12.25) and push to `main`. "Publish the game" builds the installer, installs, plays and uninstalls it on a Windows machine, and only then releases it. A push to another branch does all but the release.
- `tools/web_single.py` packs the game into one HTML file for quick looks. It is no longer released.

## What this is

**Simples** (working title; earlier "The Herbalist") is a 2D herbalism and potion-making game for an Android tablet in landscape. Albert (the owner) installs APKs by hand. The pitch: "PotionCraft, but cooler, with plant tending", and later "Papers Please as a village herbalist". The original idea is in `docs/GDD_original_herbalist.md`. The design document and the full per-version build log are in `docs/DESIGN.md`.

Core loop:
- **Grow:** plants grow from genomes and are drawn procedurally. They sway, droop when thirsty and lean toward the light. Each has a lookalike twin that differs by one or two traits.
- **Harvest and prepare:** pick leaves, flowers, sprigs or roots, then chop, grind, dry, steep or ferment them.
- **Brew:** the cauldron has a hidden temperament state (hot/cold × wet/dry, after Culpeper). A virtue only "wakes" when the brew sits in that virtue's zone. The state shows as colour, thickness, bubbles and scent wisps, never as numbers.
- **Answer the village:** villagers knock at the door with requests that have several valid answers. A note the next morning tells you how it went.

### Design rules (from the GDD; keep them)

- **The game never records knowledge for the player.** No auto-labels and no journal of discoveries. The player writes labels and notes by hand (finger strokes) and can use stamps (✓ ? ✗).
- **No health bars or numbers for hidden state.** Read the plant or the brew by eye.
- **Doubt at every step:** lookalike twins and partly-wrong lore.
- **Mistakes stay soft or ambiguous.** Nobody dies on screen.
- **Relaxed pace:** a day/night cycle, but no real-time timers or rush.
- **Writing tone:** Kiki's Delivery Service mood with Ursula K. Le Guin's quiet prose. Keep the herbalist's gender open, and never use "missus" or similar.
- **Leave these open (ask Albert):** the third resource (besides money and reputation), how dark mistakes may get, music, label style, the art style (being redone, see STATUS) and which tablet.

## Repo layout

```
game/                Godot 4.7 project (open this folder in Godot)
  project.godot      GL Compatibility renderer, base 1920x1200 landscape, touch emulated from mouse
  export_presets.cfg Android preset (keystore fields left empty on purpose, see below)
  scenes/garden.tscn the main (only) scene; scripts build everything at runtime
  scripts/           all game code (see the map below)
  shaders/           liquid, dip, senses (screen effects), woozy
  assets/art|audio|fonts  imported game assets (*.import files are committed)
  tests/             SceneTree test scripts (print-based), run headless or under xvfb
tools/               art and audio generators, image cut-out helpers, test runner
art/                 art SOURCES: raw generated images and their prompt logs (not used at runtime)
docs/                DESIGN.md (design doc and build log), STATUS.md, original GDD, old style studies
```

## Setup

- **Godot 4.7.2 stable** (`godot` on PATH) with the matching export templates (4.7.2.stable).
- **For Android export:**
  - an Android SDK, and JDK 17 or 21;
  - in Godot's editor settings, set `export/android/android_sdk_path` and `export/android/java_sdk_path`;
  - a debug keystore for debug builds.
- **The release keystore is not in the repo, and never should be.**
  - Albert has it, with its user and password, in the project backup zip from the Cowork session (`keys/simples-release.keystore`).
  - The package is `org.karoteno.simples`. A new APK only installs over the old one if it is signed with the same key.
  - Supply it to Godot through environment variables:
  ```
  export GODOT_ANDROID_KEYSTORE_RELEASE_PATH=/path/to/simples-release.keystore
  export GODOT_ANDROID_KEYSTORE_RELEASE_USER=...
  export GODOT_ANDROID_KEYSTORE_RELEASE_PASSWORD=...
  ```
- **Tests:** `xvfb-run` (any X virtual framebuffer).
- **Tools:**
  - Python 3 with numpy, pillow, scipy and scikit-image.
  - `ffmpeg` for the audio scripts.
  - The `gcloud` CLI, logged in, for `tools/gen.py`. It also needs `SIMPLES_GCP_PROJECT` set to the Google Cloud project with Vertex AI enabled; ask Albert for it.

## Build and run

```bash
cd game
godot --headless --import            # after cloning, or after adding a class_name script or an asset
godot --path .                       # run on desktop (mouse = touch)
godot --headless --check-only -s scripts/foo.gd   # quick syntax check of one script
```

To build the APK:
1. Bump `version/code` (an integer, +1 each build; 0.41 was 44) and `version/name` in `game/export_presets.cfg`.
2. Run:
   ```bash
   cd game && godot --headless --export-release "Android" ../build/simples-0.42.apk
   ```

`build/` is ignored by git. Give Albert the APK as a GitHub release asset or another direct download.

## Tests

```bash
tools/run_tests.sh                    # full regression list (tools/regression_tests.txt), ~15-20 min on 2 cores
tools/run_tests.sh skim_test steep_test
# one test by hand:
cd game && SIMPLES_SAVE=/tmp/x.save xvfb-run -a -s "-screen 0 1920x1200x24" \
  godot --rendering-driver opengl3 --resolution 1920x1200 -s res://tests/skim_test.gd
# random-input soak (run 2 different seeds before a release):
cd game && MONKEY_SEED=1 MONKEY_SECS=200 SIMPLES_SAVE=/tmp/m.save godot --headless -s res://tests/monkey_test.gd
```

- A test passes when its log ends `exit 0` and contains no `SCRIPT ERROR`.
- Tests print what they observe. They don't assert, so **read the output** of any test touching what you changed.
- Many tests save screenshots to `/tmp/<name>shots/`. Look at them for anything visual.
- `SIMPLES_SAVE` points the save file elsewhere, so tests never touch a real save and can run in parallel.
- `MONKEY_TRACE=1` prints every monkey step.
- Files named `*_shot*.gd` and `perf_*.gd` are one-off screenshot and profiling scripts, not regression tests.

## Code map (game/scripts)

- **`garden.gd`: the central controller.**
  - Builds the world as one horizontal strip of rooms: glasshouse | hearth | shop | lane | river, with the cellar placed beyond the strip at `world_w + 800`.
  - Owns touch handling. `_down` claims a touch by giving it a `role`; `_move` and `_up` dispatch on that role. Hearth roles are forwarded to `hearth.claim/move/up`.
  - Also owns edge-panning, room navigation (`RoomNav`, `_go_room`, `go_down`/`go_up` for the cellar), sleep (`_sleep()`, plus the morning callback that runs every `night()`), weather and seasons, the cat, birds, bees and saving triggers.
  - **To add a new touchable object:** add its role to the `move`/`up` dispatch lists, and, if it can be held near the screen edge, to the edge-pan and "keeps to finger" lists.
- **Rooms:**
  - `hearth.gd`: worktable, cauldron, fire, bottles, crock, still, stores, instruments, skimmer, steeping jars, almanac, trapdoor.
  - `shop.gd`: door, visitors, counter, mail, pedlar, post box, notes.
  - `lane.gd`, `river.gd`, `cellar.gd` (Cellar extends Lane).
- **Plants:**
  - `genome.gd`: `SPECIES` and their twins. A twin's id is the base id plus "2". Also flame, water and taste tests, smells, and hybrids.
  - `plant.gd`: growth, needs, drawing, slugs, ladybirds and a frame-skip for idle plants.
  - `plant_art.gd`, `herb.gd` (a harvested piece), `pot.gd`.
- **Brewing:**
  - `brew.gd` is the hidden state. It holds parts, the temperament point, strengths, virtues awake, bane (harm), impurity and scum, honey and spirit.
  - `cauldron.gd` makes it visible, with dye swirls, bubbles, wisps and the scum layer.
  - Related: `crock.gd` (fermenting), `alembic.gd` (still), `steep_jar.gd` (tinctures), `mortar.gd`, `board.gd`, `rack.gd` (drying).
- **Village:**
  - `requests.gd`: `LIST` holds every request. Fields: `accept`, plus the condition flags avoid, mild, pure, aged, keeps, sweet, clear, dusk and post. Threads are chained with `after`. Some requests carry specimen, wants or tool fields.
  - `judge()` returns verdict strings; `REP` holds reputation per verdict.
  - Notes come back the next morning via `shop.night()`.
- **Paper:** `paper.gd` holds every writing surface: notebook, bottle and jar labels, the herbal's margins, the almanac and notes. Strokes are stored normalised to their rect.
- **Save:** `save.gd`, with `save()` and `load_into()`.
  - It writes to `PATH.tmp` and then renames over the real file.
  - On load, a damaged file falls back to `PATH.bak`, the copy made at the last good load.
  - **Old saves must keep loading:** always read with `.get(key, default)`.
- **Other:**
  - `herbal.gd`: E.W.'s old herbal. **Only append new pages at the end**, because players' margin notes are stored by page index.
  - `snd.gd` (sound helpers), `weather.gd`, `seasons.gd` (4 seasons × 16 days), `senses.gd` (taste and smell text, screen effects), `settings.gd`.

## Gotchas (each one cost real time)

- **Looping audio volume.** Always use `Snd.set_vol(player, db)` to change it per frame. Setting `volume_db` every frame on playing streams crashed the audio mixer thread (a use-after-free). The helper only applies real changes and pauses inaudible loops.
- **Type inference.** GDScript fails to parse when a type can't be inferred from Variant/Dictionary values. Use explicit types (`var x: float = d.get(...)`).
- **New `class_name` script or new asset:** run `godot --headless --import` before tests, or the class or resource won't resolve.
- **`get_meta(name, null)`** logs an error when the meta is missing. Check with `has_meta` first.
- **Positions:** things on the floor under the hearth worktable report the table top as their surface (`hearth.surface_y`), so a loose item there pops up onto the table.
- **Machine speed:** on a 2-core machine the full regression takes about 15–20 minutes. Run tests in two lanes (the runner does) and don't edit scripts while a suite runs, because each test loads the scripts when it starts.

## Art and audio pipeline

- **Images:** `tools/gen.py out.png <aspect> <size> '<prompt>' [ref.png ...]` calls Vertex AI's `gemini-3-pro-image`.
  - Props are painted on pure white. `tools/cutout_border.py in out width` removes the background.
  - Glassware is painted with a flat magenta inside. `tools/glass_cut.py in out height` cuts it out and prints the inside polygon as JSON for drawing liquid behind the glass.
  - Backgrounds are imported as lossy (quality 0.85) to keep the APK small.
  - The current look is "gouache storybook". Albert **does not want this style for the real game**; see STATUS.
- **Audio:** sounds are synthesised. Run `python3 tools/sfxN.py game/assets/audio` (it needs `tools/sfx.py` next to it). `tools/music.py` makes the music stems.

## Working with Albert

- **Each release:**
  - Every playable step ends as an installable APK with a short summary.
  - Add a row to the "Build log" table in `docs/DESIGN.md`.
  - Update `docs/STATUS.md`.
- **Secrets:** never commit keystores, passwords, tokens or cloud credentials. An old GitHub token was once pasted into chat; it must never be used.
