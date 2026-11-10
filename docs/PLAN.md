# The plan: Simples 0.6, "The Craft"

*Written 10 November 2026, 17:30 UTC, by Claude, for the night Albert asked for (his words: "keep on building. Avoid building the story. Focus on the potion brewing and plant growing mechanics. Remember you are inspired by Iron Nest. Make it awesome to play. Make it feel good... Improve the graphics if you can. Use blender. Make the code more efficient. You may spawn agents for each separate task", and: "also build an introduction or tutorial, or some kind of way for a new player to understand how the game works"). The previous night's plan is `docs/archive/PLAN_0.5_witchs_night.md`.*

## What "after Iron Nest" means here

Iron Nest puts you in one room with a machine you learn by hand: every action is a lever, a crank, a valve; every reading is a needle, a glow, a sound; nothing floats on the screen; and the machine needs looking after. Simples' house should feel the same:

1. **Read the apparatus, not a bar.** The crucible's glow, the size of the bubbles, the colour of the drops, the sound of the boil. Screen-space gauges go.
2. **Work it with its own parts.** Pump the bellows, turn the pestle, drop the token in, tip the can.
3. **Every action answers.** A sound, a movement, a puff of steam, a clink. Nothing happens silently.
4. **The house needs you.** Plants want water, and give back what you give them.

## Tonight's steps

**A. Ground**
- [x] A1. This plan; the helpers started (Blender apparatus, Blender plants, sounds).
- [x] A2. Leaner code: one look-ray a frame for everything that can be used; IMGUI layout passes off; styles and colour arrays cached; fewer lights casting shadows (the tablet).

**B. Growing** (the bench becomes a garden)
- [x] B1. Pots, not plants: any seed in any empty pot; each pot keeps its plant, its stage (sown, young, bearing), its vigour and its soil's wetness; saved.
- [x] B2. Water: a can by the bench, filled at the butt; tip it on a pot; each plant has a liking (dry, moist, wet) that the book and the plant's look tell you; the soil darkens as it wets.
- [x] B3. Vigour: at dusk a plant watered to its liking and not cut bare grows stronger (more cuttings); a thirsty, drowned or stripped plant weakens. You count its flowers or berries to know what it will give.
- [x] B4. Seed: a plant at full vigour sets seed at dusk; pick it up, sow it in an empty pot; it bears two dusks later. The pedlar's seed works the same way.

**C. The machines read by eye**
- [x] C1. The six stations lose their bars: the pestle keeps time with a swinging pendulum, the aludel's coals and frost show its heats, the decoction is read by its bubbles alone.
- [x] C2. The cauldron: its heat read from the brew's surface, steam and sound; the bellows pumped by hand; the three tokens dropped in from a little tray by the pot.
- [x] C3. Bottling: the ladle fills a bottle in the brew's colour, the cork goes in, the bottle goes to the dresser.

**D. Feel**
- [x] D1. Footsteps and a little weight to walking; boards that creak.
- [x] D2. Sparks, steam, splashes and drips, built as small meshes for the print shaders.
- [x] D3. New sounds from the helper, each wired to its action.

**E. The first lesson**
- [x] E1. On the first night, E.W.'s numbered paper tags hang on the plant, the crock, the Table, the cauldron, the can and the door, one at a time, in the order of the lesson; a lesson card in the corner says what to do and why, and ticks itself.
- [x] E2. "The craft, in short" as the first spread of E.W.'s book, and a way to replay the lesson.

**F. The look (Blender)**
- [x] F1. The six stations' apparatus modelled, with the moving parts left to code.
- [x] F2. The ten plants, grown in stages, with their harvested parts as separate pieces.
- [x] F3. Pots, the can, the water butt.

**G. Proof and handoff**
- [x] G1. The bots cover growing, watering, sowing, the lesson, and the new cauldron, by real clicks.
- [x] G2. Windows build and Android APK, 0.6.
- [x] G3. `CLAUDE.md`, `docs/STATUS.md`, `docs/ROADMAP.md`, `docs/DIRECTION.md` brought up to date; a summary for Albert.

## Rules for the helpers (agents)

- Only one Unity editor can run on the project, and disk is tight (about 2 GB free). Helpers never run Unity and never write under `unity/`. They write to `art/staging/<their task>/` and to new files under `tools/`; Claude integrates.
- They don't edit shared files (`tools/blender/concepts/house_kit.py`, `tools/blender/unity/unity_export.py`, `lab_room.py`); they import them.

## Log (UTC)
- **17:30** Plan written after reading the craft's code and the stations' screenshots.
- **17:30** Helpers started: the stations' apparatus and the plants in Blender, the sounds. The sounds came back in 3 minutes (26 of them, unheard: nothing here has speakers).
- **17:30** Leaner code: one look-ray a frame shared by every usable thing (there were about 30 rays a frame); IMGUI's layout pass off everywhere (nothing uses GUILayout); no GUIStyle made per frame (there were 18); colour arrays reused; only the hearth (and a spot over the Table) cast shadows, down from 18 shadow maps to 7. Footsteps on the boards, a creak on one board in eight (always the same boards), a little rise and fall of the head. Both bots pass.
- **17:50** The garden: ten pots, vigour, wetness and likings, growth at dawn ("On the bench" on the dawn page), seed set at full vigour and sown in empty pots, a watering can and a bucket. The stations lost their bars (the mortar has a pendulum and visibly smoothing paste, the pot darkens and steams, the aludel grows white flowers) and strike a brass token when they succeed. The cauldron is worked by hand: bellows, a token tray on the rim, a brew that shines when its heat is right, the brass mirror drawn on the mirror, a sand-glass, a bottle ladled and corked. Pooled steam, smoke, sparks and splashes (Fx.cs).
- **18:00** E.W.'s first lesson: eight steps with swaying paper tags and a card; the book opens on "The craft, in short" and "Of the bench". The night bot follows the lesson through a night and passes everything.
- **18:06** The helpers' Blender work came back after about 45 minutes each: ten plants in three stages with countable parts, and the stations' apparatus, the cauldron's bellows and a garden kit. Integrated through ApparatusKit (pieces by name, hinged moving parts on their anchors) and PlantShapes; the room's crude stand-ins removed from lab_room.py and the room re-exported. Found that soil, steam and tags used surface classes 6 and 7 (snow and pine), which print in the outdoor navy; moved them.
- **19:20** 0.6 released after both bots passed (Windows zip 50 MB, APK 47 MB), as a safe point; the night goes on. Bottles modelled by a helper (eight shapes, one per potion by its name, the stoneware jar for "?"); glints the first time a potion is made; stations murmur; `tools/garden_sim.py` (a helper) found care pays about double; one forgotten night now only makes a plant thirsty.
- **19:40** After the release: the crock puffs at its peak, the still's drops ring (and are pooled), E.W.'s letter fits its page, bigger walk boxes round the new furnace, brazier and crock, a calmer HUD. Greenfly: a plant that suffered may catch them and pass them on; hold E to pick them off. A helper is modelling the Alchemy Table's stand and instruments.
- **20:05** The Alchemy Table modelled by a helper (oak stand, lamp, instruments, a chalk and incense corner); its instruments still take clicks. The brew's right heat now shows as motes of its colour rising, not only a brighter surface. All four bots pass. The cauldron's tray, jug, whisk, salt box and sand-glass are being modelled.
- **20:45** The cauldron's tools modelled (jug, whisk, salt box, token tray, sand-glass on brackets off the rim). A code review of the garden, pots, can, lesson and cauldron found real bugs (a second brew began at the last one's heat; tokens could drop twice; seed came from stripped or infested plants; a finger could only pick greenfly at the centre of the screen); all fixed. The room's Blender wobble made stable. Each station has a small idle life. A helper is modelling the callers' figures.
- **21:20** The callers' figures modelled by a helper (bodies, head, coverings, carried things, a forearm hinged to reach), matching their woodcut portraits; the priest wears a robe, the pedlar a cloak, Hob carries a crook. All bots pass. Next: the final release and the summary.
- **21:37** 0.6 released after both bots passed: `unity/Builds/Simples-0.6-Windows.zip` (51 MB) and `Simples-0.6.apk` (48 MB, version code 9). Sent to Albert with the summary; the hourly check-in switched off.

