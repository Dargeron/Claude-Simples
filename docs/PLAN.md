# The plan: Simples 0.5, "The Witch's Night"

*Written 9 November 2026, 23:40 UTC, by Claude (Fable), given full leadership by Albert for nine hours while he sleeps. This file is the working plan for that night; when it's done, the long-term plan for the next agents is `docs/ROADMAP.md` and the design is `docs/DIRECTION.md`.*

## The review, in short

What works, and stays:
- **The look.** The real-time linocut print (bistre indoors, navy outdoors, amber flames, colour only for living things and magic) is the game's face. Albert likes how it moves.
- **Albert's alchemy.** Four hidden elements, six paths, three Ingredients triangulated by hand on the brass Table, 72 potions on single squares, a cauldron skill game. It's built and it plays end to end.
- **The test rigs.** `-stationdemo`, `-inputprobe`, `-tabledemo`, `-tour`.

What's missing (the whole reason to play):
1. **Nobody comes to the door.** The pitch is "Papers, Please as a village herbalist": people with needs and hidden truths, answers with consequences. The 3D game has none of it. A potion goes on a dresser and nothing happens.
2. **Nothing is scarce and nothing is at stake.** Plants regrow in 15 seconds; there's no night, no silver, no goodwill, no way to lose.
3. **Nothing tells you where a potion lies.** 72 potions hide in 625 squares, with no lore, no incense, no way to plan without spending Ingredients.
4. **It's silent,** the panels are in Arial, and the big room lost the look test's bold blacks and calm paper.
5. **The next agent has no map:** `CLAUDE.md` still describes the Godot game; the build scripts live in a scratch folder.

## Tonight's steps

**A. Ground** (so everything after is faster)
- [x] A1. Build and test scripts into `tools/unity/` (they were in a scratch folder).
- [x] A2. `docs/DIRECTION.md`: the game's rules as decided tonight.

**B. The night** (the game loop)
- [x] B1. Game state: night number, silver, goodwill, reputation, flags; one rules file; save and continue.
- [x] B2. Scarcity: each plant bears a few parts a night; the night candle burns a notch per station use and brew; snuff it to sleep.
- [x] B3. The door: a hatch in the front door, the snow lane and far village lights outside, a caller's figure with a lantern.
- [x] B4. Callers: knock, speak, wait; hand over a bottle or send them away.
- [x] B5. Dawn: a note under the door for each caller (what your answer did), silver / goodwill / reputation, the tithe; the torches if goodwill runs out; begin again or wake at the last dusk.

**C. The people** (content)
- [x] C1. The request format and five callers written as the pattern (`unity/Assets/Simples/Data/requests.json`).
- [x] C2. Five nights of callers with story threads between them; every caller answers to every minor potion, to a useless brew, and to a shut door.

**D. Finding potions**
- [x] D1. E.W.'s grimoire on the lectern: lore for the eight minor branches (some of it wrong), three starter recipes.
- [x] D2. Proofs: every Ingredient once made leaves a tin proof in the Table's drawer, to plan with for free.
- [x] D3. Incense: burn a cone on a square; the smoke gathers where a potion lies within the nine squares. The pedlar sells cones.

**E. Feel**
- [x] E1. Sound: fire, the brew by its heat, the stations, knocks, pages, coins, a winter night, music.
- [x] E2. An old-style serif face on every panel; a title page.
- [x] E3. The room's values: calm paper walls, dark beams and floor.
- [x] E4. Callers' woodcut portraits (Vertex), if time allows.

**F. Proof and handoff**
- [x] F1. `-nightdemo`: a bot plays two nights through real game paths; the input probe covers the door.
- [x] F2. Windows build and Android APK, 0.5.
- [x] F3. `CLAUDE.md` rewritten Unity-first; `docs/ROADMAP.md` with a week of work cut into tasks a smaller model can do; `docs/STATUS.md`.
- [x] F4. Morning summary to Albert.

## Log (UTC)
- **23:40** Plan written after reading every doc, the data and the code.
- **00:00** The night loop built and running on its first compile: title, dusk, callers at the hatch, the candle, dawn's notes, the torches, the epilogue; the book, proofs, incense; one look for every panel; sounds. `-nightdemo` passes 22 of 24 checks (the two misses were only missing content).
- **00:10** The container restarted mid-run (nothing lost). Three writers delivered 21 callers; with Tobin and Brother Anselm that is 23 callers and 361 endings over five nights. `tools/story_sim.py` finds no holes in any path. News lines and the epilogue written. Tone settings changed for the big room.
- **00:26** Added: a cup of Truth at the hatch, portraits beside the caller's words (being made), a pause page, the night starting at the candle by the door, the caller's ask in the HUD. `-nightdemo` and `-inputprobe` pass every check.
- **00:28 to 04:50** Nothing: the account's usage limit stopped the session (three writers and a portrait maker had run at once), and it reset at 04:00. The portrait maker had finished all 18 portraits and the title picture before it stopped.
- **05:05** 0.5 built (Windows zip 48 MB, APK 45 MB) after both bots passed, and sent to Albert with screenshots. `CLAUDE.md` rewritten Unity-first; `docs/ROADMAP.md` and `docs/STATUS.md` written.
- **05:15** Fixed: "begin again" kept the old life's bottles (the shelf's list is static). Added: chalk marks on the Table, callers walking up the lane, incense smoke, ink scroll bars, a third cutting on the first night. The bot now also wakes at the last dusk, plays to the last page and begins again. Building 0.5.1.
- **05:35** Found the night's worst mistake before Albert did: every button was Unity's `GUI.Button`, and Unity sends IMGUI no input in a built player when only the Input System package is active. Both bots had passed because they call what the buttons call. Wrote `Ui.Button`, `Ui.BeginScroll` and `Ui.EndScroll` (mouse and any finger, read once a frame; a drag in a list scrolls and presses nothing), replaced every button and scrolling list, and taught the input probe to click and tap buttons where they are drawn. Both bots pass. Building 0.5.2.
- **06:12** 0.5.2 built and sent (Windows zip 48 MB, APK 45 MB): `inputprobe` passes 42 checks, among them real clicks and taps on buttons, and a list scrolled by the wheel and by a finger. The first screenshot of the stations' list showed its level buttons cutting their own text off; they now say Easy, Medium, Hard under one line that explains them. Next: the night bot presses the buttons a player needs to get through a night.
- **06:30** The night bot now gets through a night by clicking: it lights the candle, gives the bottle (and its screenshot shows the "give Tobin the bottle of Invisibility?" question for the first time), pours a cup of Truth, sends the second caller away, snuffs the candle, sleeps through the day, buys from the pedlar, turns the book's page, wakes at the last dusk and begins again, all through buttons. Its first run failed, usefully: it clicked where a button had been a frame before the panel laid itself out anew, so both bots now wait for a button to stand still. The question at the hatch can't be answered by a double click. The pause page says how to move. Both bots pass (41 and 42 checks). Building 0.5.3, the last of the night.
- **06:40** 0.5.3 built and sent (both bots pass; `stationdemo` wins all six stations and brews). Wrote `tools/unity/setup.sh`: the next agent will most likely wake in an empty machine, and nothing said how Unity got onto this one.

