# Status

## Simples in 3D (Unity): where things stand

*Updated 2026-10-29 (the night shift: `docs/NIGHT_PLAN.md`).*

- **The game is moving to Unity, in 3D first person, PC first.** The Lab design is in `docs/LAB_DESIGN.md`; how the Unity project works and builds is in `unity/README.md`. The Godot game below stays as the reference for systems and content.
- **Prototype 0.4** (Windows build and Android APK, 29 October): the first playable Lab. The whole loop plays:
  1. harvest one of six plants on the bench under the window (its part goes into the pouch, with its elements in words);
  2. make an Ingredient at one of the six path stations, each a ten-second minigame at three difficulties (`docs/MINIGAMES.md`); its brass token goes to the Alchemy Table's tray;
  3. on the Alchemy Table, set three tokens on their squares and find their point with the silver compass and silk threads;
  4. brew them at the cauldron (raise the heat, add in the band, hold the point on its square in the brass mirror); a finished potion stands as a bottle on the dresser, and its square is enamelled on the Table.
  - The Lab is the bigger room: 10 × 8 m, the cauldron in the middle under a tall hood (`tools/blender/unity/lab_room.py`).
  - Test by bot: `-stationdemo <prefix>` (the whole loop) and `-tabledemo <prefix>` (the Table alone) take screenshots; `-tour <prefix>` photographs the room.
  - Not yet tried by Albert. His morning review list is in `docs/NIGHT_PLAN.md`.
- **Look test 0.3** before it: a walkable corner of the Lab in the linocut look. Albert's verdict: it moves and feels really well. Settled: navy outdoors, bistre in the house, amber flames, plants and potions in colour; marks fixed to surfaces, few specks.
- **Brewing is Albert's alchemy design** (`docs/ALCHEMY.md`; the branches and the 72 potions agreed on 28 October in `docs/REGIONS.md`):
  - plant parts carry four hidden elements;
  - six paths turn a part into an Ingredient;
  - three Ingredients are triangulated by hand on the brass **Alchemy Table**, 25 × 25 squares in 24 branches of magic around an empty centre (16 great, 8 minor);
  - every potion is one square;
  - the cauldron is a skill game that sets the odds.
  - The Table is brass and silver instruments, no chalk (Albert, 28 October).
  - The witch's-night coin system in `docs/BREWING.md` is superseded; its darkness and its choices at the door still stand.
- **Next steps:** Albert plays 0.4 and says what to change. Open after that: the other plants (the ten in `plants.json`), finding potions with incense, quantities for stronger potions, customers and stories; the earlier vertical-slice plan (hands, hearth, balance, lectern, door).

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
