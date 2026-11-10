# Roadmap: what to build next

*Written 10 November 2026 by Claude (Fable) at the end of the night that made 0.5. It is for whoever works on Simples next, human or model. Read `DIRECTION.md` first: it says what the game is. This file says what to do, in what order, and how to know it's done.*

## How to use this file

- **Albert's word comes first.** He has not played 0.5 yet. Whatever he says after playing it goes to the top, above everything here.
- **Take tasks from the top of a track.** Each task says what to change, where, and how to check it. Sizes: **S** is under an hour, **M** is a session, **L** is several.
- **On a new machine:** `tools/unity/setup.sh` first (see "Setup" in `CLAUDE.md`). It needs Albert once, for Unity's licence.
- **Before starting any task:** `tools/unity/build.sh`, then `tools/unity/run.sh nightdemo` and `tools/unity/run.sh inputprobe`. Both must end "all checks passed". Run them again before committing.
- **After finishing a task:** tick it here, add a line to `STATUS.md`, commit and push.
- **Don't decide what's Albert's.** Tasks marked **(ask Albert)** need his answer first. Put the question in `STATUS.md` under "Waiting on Albert" and take another task.
- **Stories are written to a pattern.** `WRITING_CALLERS.md` has the voice and the format. Run `tools/check_callers.py` and `tools/story_sim.py` after touching any caller.

## Track 0: after Albert plays (do these first, when he answers)

- [ ] **0.0 Do the buttons answer? (S)** 0.5 and 0.5.1 drew every button with `GUI.Button`, which gets no input in a built player (see the gotcha in `CLAUDE.md`). 0.5.2 replaced them with `Ui.Button`, and since 0.5.3 both bots click and tap the real buttons, but no person has pressed one on a real PC or tablet yet. Ask Albert first of all: does "Begin" work, does "Step back", does the dawn page scroll (wheel, drag, arrows)? If one doesn't, that is the only task until it does. The code is the last section of `Ui.cs`.
- [ ] **0.1 Collect his notes** into `STATUS.md`, sorted into: broken, confusing, not fun, wanted. Fix "broken" at once.
- [ ] **0.2 Tune the night's numbers (S).** All in `Rules` (`unity/Assets/Simples/Scripts/Night/Game.cs`): cuttings a night, candle notches, when callers knock, the tithe, prices. Change one number at a time and say why in the commit.
- [ ] **0.3 Tune the minigames (M).** Each station's margins are in its own file (`Calcination.cs` and so on), keyed on `Hardness` (0 Easy, 0.5 Medium, 1 Hard). The cauldron's are in `CauldronGame.cs` (`band`, `drift`, `SetFor`). If he says one is too hard or too dull, change that one only.

## Track A: make what exists feel good

- [ ] **A1. Hear it (S).** Nobody has listened to 0.5: it was made on a machine with no speakers. Play it with sound. For each sound that is too loud, too quiet, wrong or missing, fix it in the call (`Sfx.Play("name", volume)`). The sounds are in `Resources/Audio`; more can be made with `tools/sfx*.py` (see `CLAUDE.md`). Done when: a full night has no silence where something happens and nothing that hurts.
- [ ] **A1b. A sound for buttons (S) (ask Albert).** Buttons are silent. Try `Sfx.Play("thunk", 0.2f)` where `Ui.Button` returns true; a page turn already sounds on the pages that call `Sfx.Play("page")`, so don't double those. Only Albert can say whether it's pleasant.
- [x] **A2. The stations' apparatus, modelled (L, one station at a time).** Today each station is built from boxes and cylinders in code (`Build()` in `Calcination.cs` and the rest). Model each properly in Blender, in the room's style, as part of `tools/blender/unity/lab_room.py` (see how the cauldron and the brazier are made there), and keep in code only the parts that move (the crucible, the lid, the flask, the pestle, the pot, the cloth). Order: the still, the aludel, the crock, the mortar, the furnace, the trammel. Done when: `tools/unity/run.sh stationdemo` still wins all six, and the screenshots look made, not placed. **Done in 0.6** by a Blender helper: `tools/blender/unity/apparatus.py` -> `Resources/Models/Apparatus.fbx`, loaded by `ApparatusKit`; moving parts stay in code.
- [ ] **A3. A hand at the hatch (S).** Callers walk up the lane and away again (`Door.WalkUp`, `Door.WalkAway`). Let them reach a hand to the hatch's shelf when given a bottle, and show the bottle going. Figures are built in `CallerFigure.cs`.
- [ ] **A4. Better figures (M).** `CallerFigure.Build` makes a cone, a head and a hat. Give each `head` and `carries` kind a truer shape (a real hood with a dark opening, a coif, a tonsure; a crook for Hob), and let `look` take an optional `"cloak"` tone. Check every caller at the hatch with `-nightdemo` screenshots.
- [x] **A5. Small effects (M).** Incense smoke is done (`AlchemyTable.Smoke`: copy its way of doing it). Next: steam over the cauldron by its heat (`Brew.cs`); sparks when the bellows work; a splash when an Ingredient drops. No particle system is set up for the print shaders: build small meshes with `MeshKit` and move them. **Done in 0.6:** `Fx.cs` (pooled steam, smoke, sparks, splashes, struck tokens), steam and spitting at the cauldron and the decoction, sparks from the bellows.
- [ ] **A6. Furniture you can't walk through (S).** Only the invisible boxes in `LabSceneBuilder.MakeWalls` stop the walker. Add boxes for the west shelves and anything else Albert walks through. Keep them on the Ignore Raycast layer.
- [ ] **A7. The dawn as a thing in the room (M) (ask Albert).** Today dawn is a page. An idea: notes really lie on the floor by the door and are picked up one by one. Only if Albert wants it.

## Track B: deepen the alchemy

- [ ] **B1. The player's own marks, on bottles (S).** The original idea of the game: the player writes their own notes. The Table has a Chalk tool (tick, query, cross on any square; `AlchemyTable.SetChalk`, saved in `SaveData.chalk`). Do the same for bottles: an unknown "?" bottle can be given one of the three marks at the dresser, shown wherever the bottle is listed.
- [ ] **B2. `potions.py` on exact arithmetic (S).** `tools/alchemy/potions.py` still places potions using float rounding. Make it use `tools/alchemy/exact.py`, rerun it, and confirm with `git diff` that no potion moved. Then `tools/alchemy/check_grimoire.py` must still pass.
- [ ] **B3. Stronger potions (L) (ask Albert how they should change endings).** Albert's rule: two or three of each Ingredient make a medium or strong potion, with tighter margins; a perfect brew is one level stronger. Needs: a strength on `Bottles.Item` and `BottleSave`, the cauldron taking six or nine tokens, and callers' endings that care (`"when": ["Sleep+"]`?). Design the ending format with Albert before building.
- [ ] **B4. The doubling instrument and the outer ring (L).** `Ingredient.doubled` already exists and doubled tokens can lie on the brass field round the plate. Add the instrument (sold by the pedlar in chapter two), and write the lore for the sixteen great branches into the book. Check reach with `tools/alchemy/exact.py`.
- [ ] **B5. Each potion's own twist at the cauldron (M).** `MINIGAMES.md`, "Later". Today the heat and the drift come only from the branch.
- [ ] **B6. The other minigame ideas (L).** `ALCHEMY.md` lists three per path. The second and third could be the Hard variants, or instruments the pedlar sells.
- [x] **B7. Plants worth looking at (M).** The ten plants are built in `Plant.cs` from stems and blobs. Draw each from its real shape (mandrake's forked root, henbane's veined bells). Later: twins and identification, as in the 2D game (`game/scripts/genome.gd` has the idea). **Done in 0.6:** `tools/blender/unity/plants.py` -> `Resources/Models/Plants.fbx`, ten plants in three stages with countable parts (`PlantShapes.cs`). Twins and identification are still to do (F6 below).

## Track F: the craft (after 0.6, "The Craft")

0.6 made brewing and growing physical, after Iron Nest (`DIRECTION.md`, "The craft" and "The garden"). These take it further. Each must keep the rule: nothing is read from a bar on the screen.

- [ ] **F1. Ask Albert how it reads (S) (ask Albert).** Is each station readable without the old bars? Is the cauldron's shine enough to find the heat? Fix only what he finds hard, by making the apparatus's own sign clearer (a brighter glow, a louder sound), never by bringing a bar back.
- [ ] **F2. Tune the garden (S).** The numbers are in `Rules` (vigour, likings, tolerance, drying, pouring). Use `tools/story_sim.py`'s idea: write `tools/garden_sim.py` that plays five nights of watering by a careless, an average and a careful player, and print the cuttings each gets. A careful player should end chapter one with about one and a half times the cuttings of a careless one.
- [x] **F3. Pests (M).** **Done in 0.6** as greenfly (`Garden.Grow`, `Pot.PickAphids`, `Rules.Aphid*`): caught by plants that suffered, spread to neighbours, picked off by holding E. Ladybirds are still an idea; add them to `tools/garden_sim.py` before tuning.
- [ ] **F4. Light and warmth (M) (ask Albert).** Pots could be carried (pick up with E, set down on the bench, the sill or the hearth's shelf): the sill is light and cold, the hearth warm and dark. Each plant wants one. It makes the garden a small puzzle of places. Needs a carried-object system like the can's (`WateringCan.cs` shows the way: parented to the camera, Q to set down, put down by itself when a workplace is entered).
- [ ] **F5. Carry tokens by hand (M).** Today a struck token jumps out of the station and appears on the Table's tray. Iron Nest would make you carry it. Try: the token waits in the station's own small dish; picking it up puts it in a "pocket" (shown in the HUD as brass discs); the Table's tray takes them when you use the Table. Keep the old way if Albert finds the walking tedious.
- [ ] **F6. Twins and identification (L).** From the Godot game (`game/scripts/genome.gd`): some seeds grow a lookalike twin that is harmful. Tell them by a test at a station (taste, burn, the water glass). Needs plant variants in `plants.py` (a twin with a small visible difference: leaf shape, berry colour).
- [ ] **F7. Each station's Hard variant as its own game (L).** `MINIGAMES.md` lists three ideas per path. Hard could use the second, so Hard is a different skill, not just narrower margins.
- [x] **F8. The Table's instruments, modelled (M).** **Done in 0.6:** `tools/blender/unity/table.py` -> `Resources/Models/Table.fbx` (the oak stand with its token tray and drawer, the hanging lamp, the dividers, the silk spool, the nail dish, chalk and incense). The open compass, the threads and nails, the incense cones and the trigon in use are still code-built: model them the same way next.
- [x] **F9. The potion bottles, modelled (S).** **Done in 0.6:** `Resources/Models/Bottles.fbx` from `tools/blender/unity/bottles.py`, eight shapes; `Bottle.cs` picks one from the potion's name, and the stoneware jar for an unknown "?".
- [ ] **F10. Crossing plants (L) (ask Albert first: it adds plants to the alchemy).** The Godot game let you cross plants with a pollen brush. Here a cross could make a seed whose plant's four elements are the mean of its parents', nudged a little: its Ingredients land on new squares of the Table, so growing opens brewing. Rules to settle with Albert: which crosses are allowed, whether a hybrid's elements are shown (no: like any plant, felt in words when cut), and how many hybrids a chapter may hold. Check reach with `tools/alchemy/exact.py`; never move a potion.
- [ ] **F11. Each station's own small life (S).** 0.6 gave each station a murmur (its fire, the crock working). More could follow the same way: the still's drops ring in the glass, the furnace's coals settle with a crackle now and then, the aludel ticks as it cools. One sound or one small movement per station, never a bar.
- [ ] **F12. The unknown potion's odds (S) (ask Albert).** A brew that lands on an empty square slips onto a neighbouring potion's square, unknown ("?"), with chance 1 - quality (`CauldronGame.Finish`): a careless brew next to a potion makes an unknown one 80% of the time, which a player can farm. A code review found the older comment promised at most 10%. Decide with Albert which it should be; then one number in `Finish` (and the comment) changes.

## Track C: the story

- [ ] **C1. Read chapter one aloud (S).** Read every caller's lines and endings (`Data/Callers/*.json`) for slips: a name spelled two ways, a fact that contradicts another file (who holds the manor: the files treat it as Lady Isolde's house, with the baron in his own hall), an ending over 60 words. Fix only slips; don't rewrite.
- [ ] **C2. Reputation matters (M).** `Game.S.reputation` is counted and never used. Let callers require it: add `"reputation": 2` to the caller format (`Callers.For`), `tools/check_callers.py` and `tools/story_sim.py`.
- [ ] **C3. Chapter two, nights 6 to 10 (L) (ask Albert for the spine first).** A spine is proposed in `CHAPTER_TWO.md` ("The Lenten Court": the bishop's Official holds a court in the valley, and the witnesses come to your hatch at night), with the files to write, what must be built and five questions for Albert. Don't start before he answers them. What chapter one leaves open, by flag:
  - `prior_rules` / `prior_exposed`: the priory and Harrow Wood's timber;
  - `simpler_named`, `agnes_named_you`: the bishop's court sits at Candlemas, and the player's name is before it;
  - `farms_*`, `valley_plague`: who is left in the valley, and who they blame;
  - `ellen_*`: where Ellen is, and what she left;
  - `isolde_*`, `manor_*`: a lady who knows what the house will sell;
  - `bailiff_*`: a bailiff who owes, or one with nothing left to lose.
  Raise `Rules.LastNight`, move the epilogue, and write to the pattern. Every new caller needs a line in `callers_truths.json`.
- [ ] **C4. Your own potions as tools (M).** Truth at the hatch exists (`Door.OfferTruth`). Next: Animal Speech lets the player ask the cat what it saw (a line of gossip a night); Night Vision shows who else stands in the lane behind a caller. Each is one small hook; don't build a system.
- [ ] **C5. More ways to end (S).** Only goodwill 0 ends the game. An ending may already set `"over": true`. Use it where the story demands it (the friar dead on your step), and give each its own last page text (add `"overText"` to `Ending`).
- [ ] **C6. Strings out of the code (M).** The book's pages (`Grimoire.cs`), the letter and the pages between nights (`Night.cs`) are in C#. Move them to JSON beside the callers, so they can be edited and one day translated (Albert writes in Catalan, Spanish and English).

## Track D: the house

- [ ] **D1. The other rooms (L) (ask Albert).** His rule: never leave the house; it has a Lab, a Store, a loft Room and a Greenhouse. Now that the game lives at the Lab's door, ask what each other room is *for* before modelling any.
- [ ] **D2. A bed (S).** Sleeping is done at the candle. A bed by the hearth to lie down on would read better. It only needs a `Workplace` that calls `Night.Sleep()` after the candle is snuffed.
- [ ] **D3. The cat (M).** The pale cat asleep by the fire is part of the model. Give it a life: it moves between three places by night, and it looks at the door before a knock.

## Track E: under the floor

- [ ] **E1. Measure it on the tablet (S).** Nobody has run 0.5 on real hardware. Ask Albert for the frame rate feel on his tablet. If it's slow: the 18 shadow maps (see the warning in the player log), then `MobileResolution`.
- [ ] **E2. Saving mid-night (M).** The game saves only at dusk; quitting mid-night replays the night. If Albert minds: save after every answer and every brew (`Night.Capture` then `Game.Save`), with `tonight`'s states added to `SaveData`.
- [ ] **E3. Panels that aren't IMGUI (L).** Every panel is `OnGUI`, drawn by IMGUI, with the pointer read by `Ui` itself (IMGUI's own controls get no input here). It's quick to write and fine for a prototype, but it can't animate and it draws text a little soft. Move to UI Toolkit one panel at a time, starting with the dawn page. `Ui.cs` is the one place styles live. Until then: only `Ui.Button`, `Ui.BeginScroll` and `Ui.EndScroll`; never `GUI.Button`, `GUILayout` or `GUI.BeginScrollView`.
- [ ] **E4. Keep the tests honest.** When you add a thing the player can do, add a check to `NightDemo.cs` (game rules) or `InputProbe.cs` (real input). A feature with no check will break silently. A new button needs a real click: `yield return Click("its text")` in either bot, then a check of what it did. Calling the method the button calls proves nothing about the button.
- [ ] **E5. The same button text twice (S).** `Ui.Drawn` remembers where each button was last drawn by its text, so the probe can only click the last of several buttons with one text (the rows of a station's list all say "Medium"). If a test needs a particular row, give `Ui.Button` an optional `id` and key `Drawn` on it.

## Ideas, not yet tasks

- The moon's phases changing the Table (from `BREWING.md`).
- A forager who brings unknown plants, bought blind.
- Callers who lie about who they are; a second knock from the person they named.
- A market day in the lane, heard through the door.
- The torches as a scene, not a page: amber lights coming up the lane, seen through the hatch.
