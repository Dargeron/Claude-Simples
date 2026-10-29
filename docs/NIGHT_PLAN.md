# Night of 29 October 2026: the first playable Lab

*Albert asked for long work over the night, without his approval at each step. Claude works in hourly stints (a scheduled routine wakes the session every hour). Each stint continues from the first unchecked step below, commits and pushes, and adds a line to the log. Decisions Albert hasn't made are made here and listed under "For Albert's morning review", so he can overrule them.*

Albert's brief, in order:
1. **The final Alchemy Table, in the prototype.** It's brass and silver instruments (no chalk), with 3D tokens to place and all the instruments.
2. **Decide the minigames:** one for each of the 6 paths that make Ingredients, plus the cauldron.
3. **Program the first prototype:** the 6 minigames, the cauldron game, and 5 or 6 plants.
4. **The Lab:** much bigger, with room above the cauldron (a taller chimney, or the cauldron in the middle of the room).

## Steps

**A. Table, playable** (brief 1)
- [ ] A1. Look: brass plate with the engraved 25 × 25 grid and the branch names, silver instruments, a wooden stand. Concept frames from Vertex AI for reference (`art/alchemy_final/`).
- [ ] A2. Unity: the Table as an object in the Lab, its plate texture made by `tools/alchemy/table25.py`, and the data from `regions.json`.
- [ ] A3. Table view: walk up and use it, and the camera settles over the plate. Mouse and touch both work.
- [ ] A4. Brass tokens, stamped with their square. Drag one from the tray and it clicks into its exact point when dropped near its square.
- [ ] A5. Silver halving compass: pick two tokens and a nail goes in at their midpoint.
- [ ] A6. Silk threads: token to nail. Two threads cross at the potion, and that square and its name light up.
- [ ] A7. A temporary Ingredient source (plant and path from a menu), so the Table can be played before the minigames exist.
- [ ] A8. Windows build, screenshots, commit.

**B. Minigames decided** (brief 2)
- [ ] B1. `docs/MINIGAMES.md`: one minigame per path, picked from the three ideas each in `ALCHEMY.md`, plus the cauldron. Each takes about 10 seconds, has easy, medium and hard settings, and uses physical verbs with the mouse or a finger.

**C. The Lab, bigger** (brief 4)
- [ ] C1. Blender: a larger room with the cauldron in the middle under a tall hood and chimney, and places for the Table, the 6 path stations and the plants.
- [ ] C2. Scene rebuilt, walk-through screenshots.

**D. The first prototype** (brief 3)
- [ ] D1. Five or six plants in pots: harvest a part, which shows its element words.
- [ ] D2–D7. The six path minigames, one per stint, each turning a part into an Ingredient token.
- [ ] D8. The cauldron game: three Ingredients go in, cooking sets the quality, and the outcome is success, useless, or the unknown neighbouring square.
- [ ] D9. A bottle with the potion's name in-world; a labelled square on the Table.
- [ ] D10. Windows build and Android APK for Albert's morning, with a short summary.

## For Albert's morning review
*(decisions made overnight, his to overrule)*

## Log
- **00:40 UTC** Names agreed and pushed (Spark and the rest). Plan written.
