# Night of 29 October 2026: the first playable Lab

*Albert asked for long work over the night, without his approval at each step. Claude works in hourly stints (a scheduled routine wakes the session every hour). Each stint continues from the first unchecked step below, commits and pushes, and adds a line to the log. Decisions Albert hasn't made are made here and listed under "For Albert's morning review", so he can overrule them.*

Albert's brief, in order:
1. **The final Alchemy Table, in the prototype.** It's brass and silver instruments (no chalk), with 3D tokens to place and all the instruments.
2. **Decide the minigames:** one for each of the 6 paths that make Ingredients, plus the cauldron.
3. **Program the first prototype:** the 6 minigames, the cauldron game, and 5 or 6 plants.
4. **The Lab:** much bigger, with room above the cauldron (a taller chimney, or the cauldron in the middle of the room).

## Steps

**A. Table, playable** (brief 1)
- [x] A1. Look: brass plate with the engraved 25 × 25 grid and the branch names, silver instruments, a wooden stand. Concept frames from Vertex AI for reference (`art/alchemy_final/`).
- [x] A2. Unity: the Table as an object in the Lab, its plate texture made by `tools/alchemy/table25.py`, and the data from `regions.json`.
- [x] A3. Table view: walk up and use it, and the camera settles over the plate. Mouse and touch both work.
- [x] A4. Brass tokens, stamped with their square. Drag one from the tray and it clicks into its exact point when dropped near its square.
- [x] A5. Silver halving compass: pick two tokens and a nail goes in at their midpoint.
- [x] A6. Silk threads: token to nail. Two threads cross at the potion, and that square and its name light up.
- [x] A7. A temporary Ingredient source (plant and path from a menu), so the Table can be played before the minigames exist.
- [x] A8. Screenshots (`art/alchemy_final/ingame_*.jpg`) and commit. The Windows and Android builds come at the end of the night, with everything else.

**B. Minigames decided** (brief 2)
- [x] B1. `docs/MINIGAMES.md`: one minigame per path, picked from the three ideas each in `ALCHEMY.md`, plus the cauldron. Each takes about 10 seconds, has easy, medium and hard settings, and uses physical verbs with the mouse or a finger.

**C. The Lab, bigger** (brief 4)
- [x] C1. Blender: a larger room with the cauldron in the middle under a tall hood and chimney, and places for the Table, the 6 path stations and the plants.
- [x] C2. Scene rebuilt, walk-through screenshots.

**D. The first prototype** (brief 3)
- [x] D1. Five or six plants in pots: harvest a part, which shows its element words.
- [x] D2–D7. The six path minigames, one per stint, each turning a part into an Ingredient token.
- [x] D8. The cauldron game: three Ingredients go in, cooking sets the quality, and the outcome is success, useless, or the unknown neighbouring square.
- [x] D9. A bottle with the potion's name in-world; a labelled square on the Table.
- [x] D10. Windows build and Android APK (0.4-prototype) built at 02:33 UTC; they go to Albert with the morning summary.
- [x] D11. Check the prototype with real input, not only the bot: fake mouse and keys sent through the X server to the Linux player (enter a station and click its buttons, play by hand, drag a token on the Table, use the cauldron's pads). Fix what it finds and rebuild.

## For Albert's morning review
*(decisions made overnight, his to overrule)*

- **The Table is in colour,** as one of the few magical things in the printed room. It uses a new shader, Print Metal: two flat steps of shade, engraved lines printed in ink, and a small hard glint on the edges.
- **Its shape follows the first Vertex concept** (`art/alchemy_final/concept_01_object.jpg`): a square brass plate (82 cm) on a round brass field (1.32 m) where doubled Ingredients can lie, on an oak stand. A lamp hangs low over it.
- **Every potion has a square** (`unity/Assets/Simples/Data/potions.json`, made by `tools/alchemy/potions.py`).
  - Minor potions all brew from plain Ingredients. Some have dozens of recipes (Boldness has 49); some only two (Silence, Charm, Poison), which makes those good finds.
  - Most great potions need one doubled Ingredient; every rim potion needs two.
- **Tokens snap** when dropped within 1.6 squares of their stamped square; elsewhere they slide back to the tray with a note of their stamp.
- **The minigames** (`docs/MINIGAMES.md`): one per path, each testing a different skill.
  - Calcination: White heat (timing).
  - Fermentation: Burp the crock (rhythm).
  - Distillation: Catch the heart (reading a change).
  - Trituration: Steady circles (gesture).
  - Decoction: The simmer (steady control).
  - Sublimation: Hot below, cold above (two things at once).
  - The cauldron: raise the heat, add the three Ingredients in band, then hold the brew's point on its square with bellows, water, whisk and salt.
  - Failure spends the Components at every difficulty.
- **The bigger Lab** (`tools/blender/unity/lab_room.py`, screenshots in `art/lab_room/`):
  - 10 × 8 m with a 3.4 m ceiling. The cauldron hangs in the middle of the room on a long chain, under a plastered hood on four oak posts; the hood's mouth is 2.5 m up, and the chimney goes through the ceiling.
  - The six stations: the furnace (Calcination) and a brazier (Decoction) on the hearth's sides, the crock (Fermentation) on a stand by the fire, the mortar (Trituration) on the west worktable, and the still (Distillation) and the aludel (Sublimation) on a brick stove bench on the east wall.
  - Plants on a bench under the west window; the Alchemy Table in the south-east corner on a rug.
  - The first look test (`lab_corner.py`, `LabCorner.unity`) is kept as it was.
- **The six plants:** Mandrake (root), Belladonna (berry), Wolfsbane (root), Vervain (flower), Yarrow (flower) and Fern (seed), in pots on the bench under the window. Together they reach 23 of the 24 minor potions; only Silence is out of reach. A harvested part grows back in 15 seconds (no seasons yet).
- **Working a station:** walk up and press E, click or tap; the view settles on the apparatus. Choose a part from the pouch and a difficulty, play about ten seconds, and a won Ingredient's token goes to the Table's tray. Esc, the right button or "Step back" leaves; leaving mid-game spends the part.
- **The cauldron brews the three tokens on the Table's map.** The Table is where a brew is planned; its "Brew" button now sends you to the cauldron. The tokens go into the pot when the fire is lit, and walking away mid-brew spoils it.
  - The heat it wants follows the Fire–Water axis: Fire potions a hard boil, Water potions a shiver.
  - Setting: the point drifts outward and a little round, harder in the outer ring. Keys: Space or Up for the bellows, the arrows (or WASD) for the four pushes, Enter or E to add; on touch, big hold-pads.
  - Quality weighs the phases 20% / 30% / 50%.
  - An unknown potion's bottle is labelled "?"; the game keeps what it really is, for some later way of identifying it.
- **Finished bottles stand on the dresser by the door,** and the potion's square is enamelled on the Table, so its name shows when threads cross there.
- **The pantry stays,** folded away, as a testing aid for the Table.
- **Table view:** the camera leans over the plate. The mouse wheel or a pinch leans in toward a point, and a "Closer" button does it on touch.

## Log
- **00:40 UTC** Names agreed and pushed (Spark and the rest). Plan written.
- **01:10 UTC** A done: the Table plays in the Lab, with tokens, the compass, nails, threads, the lit square, zoom, the pantry and an instant brew. Demo run: `-tabledemo <prefix>` plays one brew and takes screenshots.
- **01:20 UTC** B done: `docs/MINIGAMES.md`.
- **01:26 UTC** C done: the bigger Lab, built and walked through.
- **02:20 UTC** D1–D9 done: plants, the six stations, the cauldron game and bottles all play in the Lab. Demo run: `-stationdemo <prefix>` harvests, plays every station and the cauldron by bot and takes screenshots (all six won, Boldness brewed at quality 90%).
- **02:33 UTC** D10: Windows zip (43 MB) and Android APK (39 MB, versionCode 4) built after a clean bot run. Added D11: the bot calls the games directly, so real clicks and keys haven't been through them yet.
- **03:05 UTC** D11, first finding: the cauldron could never be used. The invisible box that keeps the walker out of the fire also stopped the look ray, so E, a click or a tap never reached it. The walls are now on the Ignore Raycast layer. New `-inputprobe` test: 16 checks of real keyboard and mouse handling (harvest, three stations, the right button, token drags on the Table, a cauldron brew by keys); all pass. The 02:33 builds have the bug, so they will be rebuilt.
- **03:10 UTC** The input probe now also taps and plays with a finger on a touch screen, as on the tablet: 19 checks, all pass. Rebuilding Windows and Android with the fix.
- **03:24 UTC** D11 done. Windows and Android rebuilt with the fix after another clean bot run; every step of the plan is done. Morning summary sent, routine switched off.
