# Status

## Simples in 3D (Unity): where things stand

*Updated 2026-11-11, after the craft night (0.6, "The Craft"). What the game is: `docs/DIRECTION.md`. What to do next: `docs/ROADMAP.md`.*

**Where the work is:** branch `ccr-a95229d6-0ms1go` of `Dargeron/Claude-Simples`. On 10 November `main` still held only the first import (the Godot game and the old `CLAUDE.md`); the whole Unity game is on the branch until Albert merges it. If you have just cloned the repo and see no `unity/` folder, check that branch out.

- **Build 0.6, "The Craft"** (Windows zip and Android APK, 10 November; how it was made: `docs/PLAN.md`). Albert asked for a night on brewing and growing, after Iron Nest, with better graphics from Blender, leaner code and a tutorial, and no new story. What 0.6 adds to 0.5.3:
  - **The garden.** Ten pots; each plant bears as many cuttings as its vigour, which grows or falls at dawn by how it was watered (each plant likes dry, moist or wet soil) and whether it was cut bare. A watering can and a bucket; seed set at full vigour and sown in empty pots; ash from the furnace stirred into the can feeds the plants. A line on the dawn page says what the bench did.
  - **Machines read by eye.** The stations' bars are gone: a pendulum keeps the mortar's pace and the paste visibly smooths; the decoction darkens and steams by its heat; the aludel grows white flowers on its lid. Each success strikes a brass token that jumps out; a failure smokes.
  - **The cauldron by hand.** Pumped bellows, three brass tokens dropped from a tray on the rim, a brew that shines when its heat is right, the brass mirror drawn on the mirror, a sand-glass, a bottle ladled and corked, and glints in the potion's colour the first time it is made.
  - **E.W.'s first lesson.** On a new game's first night, paper tags hang on what to do next, and a card says what and why, eight steps from the knock to the candle. The book opens on "The craft, in short" and "Of the bench".
  - **Blender.** The six stations' apparatus, the cauldron's bellows and its tools (jug, whisk, salt box, token tray, sand-glass), the garden kit, ten plants in three stages, eight potion bottles, the Alchemy Table's oak stand, lamp and instruments, the callers' figures at the hatch: made by helper agents in `tools/blender/unity/` (`apparatus.py`, `plants.py`, `bottles.py`, `table.py`, `figures.py`), loaded by code from `Resources/Models/` (`ApparatusKit`). The room's crude stand-ins are gone.
  - **Greenfly.** A plant that suffered may catch them at dawn and pass them on; hold E to pick them off.
  - **Balance.** `tools/garden_sim.py` plays the garden's rules for careless to careful players: care pays about double; ten pots take 6 to 13 seconds of pouring a night.
  - **Feel.** Footsteps and creaking boards, steam, sparks, splashes, plants that sway and shake when cut, 26 new sounds (`tools/sfx14.py`).
  - **Leaner.** One look-ray a frame for everything usable (there were about 30), no IMGUI layout pass, no styles made per frame, 7 shadow maps instead of 18.
- **Build 0.5.3, "The Witch's Night"** (Windows zip and Android APK, 10 November), the last build before 0.6. **Use 0.5.3 (or 0.5.2), not 0.5 or 0.5.1:** those two drew every button with Unity's `GUI.Button`, which by Unity's manual gets no input in a built player when only the Input System package is active, so they very likely can't be played past the title page. Since 0.5.2 the game reads the mouse and fingers itself (`Ui.Button`, `Ui.BeginScroll`). 0.5.3 adds: the question "give this bottle?" can't be answered by a double click; the pause page says how to move. The prototype became a game:
  - **The night.** A title page, then five nights. Callers knock at the door as the night candle burns. Each names a trouble and waits for one bottle. Snuffing the candle brings dawn, and a note for each caller says what the answer did.
  - **Stakes.** Silver (a number), goodwill and reputation (shown only as how the lane treats you), a tithe on the third dawn, the torches at goodwill 0, an epilogue after night 5. Saved at every dusk.
  - **Scarcity.** Two cuttings a plant a night; a 14-notch candle that burns one notch per station try and per brew.
  - **The people.** 23 callers with 361 endings, in threads that cross: the miller's cow, Agnes and Jory, the manor's marriage, Brother Anselm and the hag in Harrow Wood (who is Ellen Wray, the player's teacher), the bailiff's child, the sweating sickness in the low farms. Each has a woodcut portrait and a line they only say under Truth.
  - **Finding potions.** E.W.'s book on the lectern (three recipes, three rhymes, lore that is partly a square off); tin proofs to plan with; incense that searches nine squares; the player's own chalk marks on the Table; a pedlar who sells incense, seed for four more plants, and a trigon.
  - **Feel.** Every panel in IM Fell English on paper; sounds from the 2D game's synthesised set; calmer tones in the room; the snow lane and the village's lights through the hatch; a title picture.
- **Tested by bots only.** `nightdemo` (the whole shape of the game, including waking at the last dusk and playing to the last page) and `inputprobe` pass every check. Since 0.5.2 the bots press the real buttons where they are drawn, through the Input System, as a device would: the probe clicks and taps a station's level, Step back, the pause page, the Table's tools and the cauldron's fire, and scrolls a list by wheel and by finger; since 0.5.3 the night bot lights the candle, gives a bottle, pours Truth, sends a caller away, buys from the pedlar, turns the book's page, snuffs the candle and turns the pages between nights by clicking. In 0.6 the night bot also checks the garden's rules, the ash, greenfly and the whole first lesson; the probe takes the can, fills it, pours by holding E, picks greenfly off and drops tokens by real presses; `stationdemo` wins all six stations and brews; `tabledemo` finds a crossing. `tools/story_sim.py` finds no holes in the story over 20,000 random playthroughs; `tools/garden_sim.py` plays the garden for careless to careful players.
- **Not tested:** by a person; on a real PC, tablet, GPU or speaker. Nobody has heard it (including the 26 new sounds). Balance (how hard a night is, how forgiving the garden is) is a first guess. The Blender models have been seen only in the bots' screenshots at 960 x 600.
- **Albert has not played 0.4 or 0.5 yet.** His list of decisions to confirm is at the end of `docs/DIRECTION.md`. The first thing to learn from him is whether the buttons answer on his PC and his tablet (`ROADMAP.md`, task 0.0).

### Waiting on Albert

- Merging branch `ccr-a95229d6-0ms1go` into `main` (or saying that work should go on living on the branch). Claude does not push to `main` or open a pull request unless he asks.
- Playing 0.5.3, and the nine points at the end of `docs/DIRECTION.md`.
- The open questions carried from before: should rim potions need more than three Ingredients (`REGIONS.md`); what the Store, Greenhouse and loft are for now that the game lives at the Lab's door.

### Known rough edges in 0.5.3

- The stations' apparatus and the callers' figures are simple shapes built in code.
- Furniture can be walked through, except where an invisible box was added.
- Quitting mid-night loses that night (the game saves at dusk).
- The panels are IMGUI: no animation, text a little soft at some sizes. Buttons make no sound. A scrolling page has a thin thumb that shows where one is; it scrolls by the wheel, by dragging the page, or by the arrow keys, not by dragging the thumb.
- The first night gives three cuttings a plant instead of two, so one failed minigame doesn't lock a beginner out of the book's first recipe. Whether that's enough is unknown.

## The Godot game (2D)

*Updated 2026-10-17, at the move from the Cowork session to Claude Code.*

## Where things stand

- **Last released build: 0.41** (versionCode 44). Albert has it on the tablet.
  - Every version from 0.1 to 0.41 is described in the "Build log" table in `docs/DESIGN.md`.
- **This source tree is ahead of 0.41: it holds unreleased 0.42 work.** The targeted tests (`skim_test`, `steep_test`, `almanac_test`) passed after the changes. **The full regression list and the monkey runs have not been run on this tree yet**, and it hasn't been exported. The changes are:
  - **Almanac you can write on.** Tap the almanac by the hearth window to take it down. You can write on the season's page with your finger, stamp ✓ ? ✗, and turn to the previous seasons or the next one; marks are kept per season and saved. Files: `props.gd` (`Almanac`), `paper.gd` ("almanac" mode), `hearth.gd`, `save.gd`, `garden.gd`.
  - **Fixes from a code review of 0.40 and 0.41:**
    - A jar is only tipped into the pail when it is uncorked, the pail isn't held and the touch wasn't cancelled. Before, letting go after a shake could dump a jar.
    - Drawing tincture off no longer weakens the jar for good: `left` was replaced by `gone`, which records the share of what was drawn out that has already gone into bottles.
    - The almanac's arrow buttons now draw correctly.
    - A murky bottle now keeps its verdict ("good" stays "good") and costs 1 reputation instead. Before, it was downgraded to "weak", which blocked story threads and tool gifts.
    - Spirit no longer leaks into the cauldron for one frame after moving it off a jar.
    - Harm in herbs tipped from a jar now reaches the compost.
    - Taste now tells you a bottle is muddy using the same rule that judges it.
    - Scum spreads over many patches after a reload.
    - Scum's rise and fall are clamped so they can't go negative.
    - Skim speed is the same in every direction.
    - A store can no longer pour into a jar through the worktable.
    - A jar is corked by tapping its cork, not its body.
    - The jar label now has the same proportions as the label editor.
- `version/code` and `version/name` in `game/export_presets.cfg` still say 44 / "0.41". Bump them to 45 / "0.42" when you export.

## What the game has (short)

- **Rooms.** Glasshouse (6 pots, drying pole, loupe, stove), hearth room, shop, lane and riverbank (wild plants, foraging), and a cellar under a trapdoor (mushroom trays).
  - The rooms sit on one wide strip. You pan across it by dragging or with a row of room buttons.
- **Plants.** 9 species pairs (a good plant and its harmful twin), plus willow bark and mushrooms (meadow cap and its deadly twin).
  - Plant needs: water, light, frost, root-bound pots.
  - Pests and helpers: aphids, slugs, ladybirds, bees.
  - Breeding: pollen brush crosses, seeds, cuttings, transplanting.
- **Preparation.** Knife, mortar, drying pole, water glass test, burn test, taste test.
- **Brewing.** Cauldron with fire and bellows, ladle stirring, virtues waking, scum and the skimmer, thermometer and hydrometer (given as gifts), and the miscalibrated temperament dial.
  - Other vessels: crock (fermenting), copper still, steeping jars, honey and spirit.
- **Village.** 87 requests from 10 villagers and the post, with conditions, threads, after-dark knocks, letters by post, specimen identification and herb requests.
  - Notes arrive the next morning; coins and reputation follow.
- **Knowing.** E.W.'s herbal (some of its lore is false), your notebook with pressed specimens, hand-written labels, ✓ ? ✗ stamps, and the almanac.
- **World.** Seasons, weather and storms, day and night, the cat, birds and butterflies, saving with a backup, and a settings card.

## Known bugs and rough edges

- **Albert's playtest of 0.41 found that:**
  - it feels confusing and starts too complex;
  - there is no tutorial;
  - things cost money you don't have;
  - there are too many screens;
  - dragging half-and-half between rooms is unpleasant;
  - objects have to be dragged from room to room;
  - it runs slowly on the tablet.

  These are design problems; the redesign below addresses them.
- **Performance.** Plants are drawn procedurally every frame; idle ones only redraw every other frame. Every room on the strip stays alive at once. Profile on the tablet after the restructure.
- A bottle that is drawing from a steeping jar is drawn in front of the jar instead of clipped into its mouth.
- A herb a jar refuses (because it's corked or full) pops up onto the worktable, because the floor under the table reports the table top as its surface.
- A jar left unshaken stays cloudy until it's emptied. This may be intended.
- What is on the skimmer's dish isn't saved; it is lost on reload. Minor.
- No feedback when you hold a store over a corked jar and nothing pours.
- Loading a damaged save prints an engine error from `get_var` before it falls back to the backup. Harmless.

## Redesign decided after the playtest (not started)

Albert chose these, and they come before any new features:

1. **Art style.** Not the current gouache. First render one scene in 5–6 very different styles and put them side by side on one page so Albert can choose. Candidates: clean ink with watercolour, flat paper-cut, hi-res pixel art, two-tone woodcut herbal, bright cel-shaded backgrounds, a soft 3D diorama. Older style studies are in `docs/style_studies_v1.html`.
2. **Four independent rooms**, switched with buttons and a quick "puff" transition, with no panning between them:
   - indoor plants plus first preparation (drying leaves and so on);
   - the Workshop (preparation and the cauldron);
   - the Garden (outdoor beds; foraging becomes "walks" that bring specimens back);
   - the Shop.
3. **No dragging between rooms.**
   - What you harvest or prepare goes into a stock that is waiting in the Workshop: drawers per herb and part, labelled by the player.
   - Filled bottles wait on the Shop shelf.
4. **Tutorial.** A pointing hand guides the first potion: pick leaves, add them to the pot, stir until the steam turns, bottle it, sell it. After that, each day unlocks one new tool or idea with a short hint, as in PotionCraft. Start with very few plants (one, then the first twin later).
5. **Money.** Start with a purse (about 20 coins) and some free seeds, so nothing early is locked behind money.

The plants, the brewing model, requests, paper and saving should all survive this. It is mostly a rebuild of the room and navigation layer, plus a new stock system.

## Next three tasks

1. **Verify and ship 0.42:**
   1. Run `tools/run_tests.sh` (the full list) and two monkey runs with different seeds. Read the outputs of the tests touching the almanac, the jars, the skimmer and the shop.
   2. Fix anything they find.
   3. Bump to 45 / "0.42", export the APK and give Albert a direct download.
2. **Art-style exploration:**
   1. Render the same Workshop scene (cauldron, a potted plant, a shelf of jars, a bottle) in 5–6 distinct styles.
   2. Put them on one comparison page with notes on tablet readability, runtime cost, and how consistently each style holds up across hundreds of generated assets.
   3. Let Albert choose before any new art goes in.
3. **Restructure into the four rooms:**
   1. Build button navigation with a puff transition.
   2. Make the Workshop ingredient stock (harvests go there automatically) and the Shop shelf (bottles go there automatically).
   3. Keep the existing systems running underneath.
   4. Then build the guided first potion and the one-new-thing-a-day unlocks, and give the player a starting purse.

## Still open (don't decide without Albert)

The third resource; how dark mistakes may get; music (composed here or by a composer later); label style; which tablet (model and stylus). The art style is being chosen now.

## Things outside the repo

- **Release keystore and its credentials.** They are in Albert's project backup zip from the Cowork session (`keys/`, and `game/export_presets.cfg` inside the zip). Builds must use that same keystore to install over 0.41.
- **The design doc was a Cowork "Claude Doc".** `docs/DESIGN.md` is its export as of revision 65. From now on, edit the repo copy.
- **Art generation** uses a Google Cloud project with Vertex AI. Set `SIMPLES_GCP_PROJECT`, and log in with `gcloud auth login`. Albert must do the sign-in.
