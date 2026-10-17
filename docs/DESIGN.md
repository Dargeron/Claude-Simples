> Exported on 2026-10-17 from the Cowork design doc (revision 65). This repo copy is now the one to edit. Current state and next tasks are in `docs/STATUS.md`.

# Simples — What Makes It Fun

Oct 16, 2026 · @Albert

Simples should be fun for twenty minutes with no story at all: you grow living plants, read them, and brew with your hands. Below is every feature I can think of that serves that, then the first prototype that tests it. Working title: Simples.

## Design pillars

Every feature is judged by five rules. A feature that breaks one goes.

1. **Hands, not menus.** Every action is a gesture with weight: you tilt the can, grind in circles, pull the cork. There is no Craft button.
2. **Read the plant, not a bar.** Plants show their state with their bodies: droop, lean, leaf colour, smell. No health bars or numbers on screen.
3. **Experiments, not recipes.** No recipe is guaranteed to work. You make a guess, test it, and write down what happened.
4. **Time does part of the work.** Drying, steeping and fermenting run over days. Planning ahead and coming back to see the result is part of the pleasure.
5. **Mistakes are interesting.** A wrong brew becomes compost, a plant tonic or a clue. Never a game-over screen.

Where we differ from PotionCraft: its brewing happens on an abstract map. Ours happens in the liquid itself and in a garden you grow, so the same knowledge works with both hands.

## The garden: tending living plants

Every plant grows from a rule set, its genome, so no two specimens look alike, and the sketch in the herbal comes from the same genome as the real plant.

**Plants that feel alive**

- You see growth every day. At dawn, a five-second time-lapse replays the night's growth.
- Plants move: they sway in the draught from the window, shiver when touched, turn toward the sun over the day and close their flowers at night.
- Each species has its own growth habits. Climbers reach for a trellis, creepers spill over the pot rim, succulents swell after rain.
- Touch is physical: stems bend under your finger and spring back.

**Needs you read from the plant's body**

- **Water.** A thirsty plant wilts. An overwatered one yellows and grows mould on the soil. Wet soil darkens and lightens as it dries.
- **Light.** Too little and stems stretch thin and pale toward the window. Too much and leaf edges scorch.
- **Warmth.** Tender plants curl near cold glass at night, so you move them.
- **Soil.** You mix your own from sand, loam, leaf mould, chalk and peat. Some herbs grow stronger in poor soil, as thyme and lavender really do.
- **Feeding.** Compost, bone meal, and nettle tea, which you brew yourself.

**Care, each one a gesture**

- Watering can: the tilt sets the flow. Overwater and it runs out of the drainage hole.
- Mister for ferns and mosses.
- Shears: snip anywhere. The plant regrows bushier from the cut, and the cutting drops into your hand.
- Pinching off flowers sends strength into the leaves.
- Staking and tying climbers.
- Repotting when roots poke through the drainage hole. Lifting the plant shows the root ball.
- Pests: tweezer off aphids, hunt slugs at night with a lantern, or release ladybirds.

**Breeding**

- Cuttings clone the exact genome.
- Seeds carry a mix of both parents.
- Hand-pollinate with a brush between two flowers to get hybrid seeds with new shapes and new properties. This also makes the lookalike plants that feed the doubt.
- A seed library of paper envelopes that you label yourself.

**Spaces**

- Windowsill: bright, few pots.
- Greenhouse: warm and humid.
- Cellar: dark, for mushrooms and forcing roots.
- Outdoor beds: weather and seasons.
- Pond edge: water plants.
- Rain waters the outdoor beds and drums on the greenhouse glass. Frost nights and wind matter too.

**Foraging walks**

- Short trips to the hedgerow, the wood edge, the riverbank and an old wall. You bring back wild specimens, cuttings and seeds.
- The wild has lookalikes, like the real hemlock and wild carrot.

**The garden as a test lab**

- Pour an unknown potion on a plant before giving it to a person. A tonic makes it shoot up, a poison wilts it, and a sleep draught closes its flowers at noon.
- Failed brews go on the compost heap. The compost carries traces of what went into it.

## Harvest: which part, when, how much

Harvesting is where tending turns into ingredients, so every choice here changes the potion.

- **Which part.** Leaf, flower, seed, root, bark, sap and fruit each carry different properties. One plant can be three different medicines, as in real herbalism.
- **When.** Before or at flowering. Mid-morning once the dew has dried, when aromatic herbs are strongest. Moon-phase lore is true for some species and false for others, so you have to test it.
- **How much.** Take up to a third and the plant recovers. Take more and it weakens. Take the root and it is gone, unless you divide it first.
- **How carefully.** Pinch leaves, snip flowers, dig roots with a trowel and shake off the soil, score bark and come back for the resin the next day. Bruised leaves lose strength.
- **Freshness.** Cut material wilts over hours on the bench, and you can see it happen.
- **Visible quality.** A good specimen looks good: colour, plumpness, scent drifting off it. No star ratings.
- **Pressing.** Press a specimen into your notebook to compare later.

## The workbench: preparing ingredients

Each tool is a small physical toy with one tension: doing it well takes attention, and overdoing it costs something.

| Tool | Gesture | What it changes | The catch |
| --- | --- | --- | --- |
| Knife and board | Tap a rhythm along the stem | Finer pieces release their virtue faster | Chopping delicate herbs too fine bruises them |
| Mortar and pestle | Drag in circles; press harder to grind faster | Leaves turn to paste, seeds to powder, and you see it happen | Over-grinding warms the paste and the scent escapes |
| Drying rack | Hang bundles, then wait | Dry herbs are stronger, drier and keep longer | Too much sun bleaches them; damp brings mould |
| Steeping jars | Pour oil or spirit, seal, shake once a day | Tinctures and oils over one to two weeks | A forgotten jar goes cloudy |
| Press | Pull the lever | Juice and oil from fruit and seeds | Pressing too hard adds bitterness from the pith |
| Cloth and sieve | Pour and squeeze | Clear potions keep longer and work more cleanly | Squeeze too hard and the sediment comes through |
| Brass scale | Drop pinches until it balances | Exact amounts make a recipe repeatable | None; it is the honest tool |
| Alembic, later | Keep the heat steady and collect drops | Distilled essence, very pure and strong | Too much heat gives a burnt note |
| Honey and vinegar | Stir in | Syrups and oxymels keep for months and hide bitterness | Too sweet weakens the effect |

Every preparation leaves a visible form (sprigs, chopped pile, paste, powder, tincture), stored in jars that you label yourself.

## The cauldron: brewing as an experiment

The brew has a hidden state, and you read it through colour, bubbles, smell and texture. "Stir until purple" is an instruction you can actually follow, and "oops, wrong plant" is something you can see happen.

**The model, borrowed from old herbals.** Culpeper's herbal rates every plant hot or cold and wet or dry, "in the second degree" and so on. We use exactly that.

- Each ingredient has a **temperament** (hot to cold, wet to dry) and one or more **virtues**: soothing, warming, binding, cleansing, sleep, clarity, courage and more.
- The brew is a point on the temperament plane. Every ingredient pulls it toward its own temperament, weighted by how much you add and how well it was prepared.
- A virtue only **wakes** when the brew sits in that virtue's zone. A sleep herb in a hot, dry brew does nothing. Cool it and add water, and the sleep wakes.
- A good potion needs the right virtues, the right temperament and the right strength. There are always several ways to get there.

&#91;embedded content: the temperament plane · four zones, three ways to push the brew\]

Every ingredient also pulls the brew toward its own corner. The zone-to-virtue pairs above are a first draft, to be tuned in the prototype.

**What you do at the cauldron**

- **Drop ingredients in.** Each one splashes, floats or sinks, and bleeds a plume of colour into the liquid. The colour swirls with a real fluid simulation.
- **Work the fire.** Pump the bellows or add wood. The flame and the bubbling respond. Leave it and the pot boils over.
- **Stir with the ladle.** Speed matters, and a vortex forms. Direction matters too: sunwise stirring binds, widdershins releases, as in folk practice.
- **Skim the foam** to remove impurities.
- **Taste with a spoon.** You get a hint (bitter, sweet, numbing), sometimes with a mild side effect, like a blurred screen for a minute.
- **Strain and pour** through cloth into a bottle.

**What you see**

- Hue follows hot to cold: amber and red against blue and green.
- Thickness follows wet to dry: thin and clear against thick and syrupy.
- Bubble size follows heat.
- Coloured wisps of scent rise, one per active virtue.
- When a virtue wakes, time slows for a beat, a chime sounds, the liquid glows, and your notebook writes a new line. This is the moment the whole game is built around.
- Colour is never the only signal. Patterns, sounds and smells repeat every state for colour-blind players.

**Reactions.** Some pairs react: they fizz, curdle, smoke, flash or invert the colour. You learn the rules by doing. A few reactions are dangerous: a small bang that blackens the pot.

**No pass or fail.** A potion has potency, purity, how well its temperament fits, and side effects. You see these in how it looks and how it acts when you test it.

**Instruments as progression.** A thermometer for heat, a hydrometer for strength, indicator paper for temperament, a loupe for crystals. Your predecessor's old dial reads temperament directly. It might be badly calibrated.

## Time: drying, steeping, fermenting

A day ends when you go to bed, and each morning something has changed: plants have grown, jars have worked, bundles have dried.

| Process | Takes | What it does |
| --- | --- | --- |
| Infusing | Minutes to hours | Gentle extraction for leaves and flowers |
| Simmering roots | An hour or more | Strong extraction for roots and bark; ruins delicate flowers |
| Drying | 2 to 4 days | Concentrates and preserves |
| Steeping in spirit or oil | 1 to 2 weeks | Tinctures and oils |
| Fermenting | 3 to 7 days | Pushes the brew toward hot and dry, and turns some virtues into others |

- **Fermentation crock.** The bubbles in the airlock slow as it finishes, and the smell changes. Left too long it turns to vinegar, which is itself an ingredient for oxymels.
- **Your handwriting is the only record.** On the tablet you write jar labels with a finger or stylus: the date, what went in, your guess. The game never labels a jar for you. Ink stamps (day numbers, small icons) are there for anyone who doesn't want to write.
- **A wall calendar** you can mark.
- **The morning time-lapse** also shows jars bubbling and bundles shrinking on the rack.

## Knowing: the herbal, your notebook, and doubt

What you know is the real progression. Tools and coins help, but the fun is going from guessing to understanding.

- **The herbal.** Your predecessor's book, with engraved sketches drawn from the same genomes as the real plants. Its entries read like old folk notes. Some are incomplete. One is wrong, and the story uses that later.
- **Your notebook.** Blank pages that you fill yourself with notes, sketches and pressed specimens. As your GDD says, the game records nothing for you: knowledge lives in your head and your handwriting, as in Outer Wilds.
- **Identification.** Hold a specimen next to the sketch and use a loupe. Compare leaf shape, vein pattern, hairs, stem cross-section (square stems mean the mint family, as in real botany), sap colour, petal count and root shape.
- **Lookalikes.** Two genomes that differ in a single property. One heals, its twin harms.
- **Tests.** Burn a leaf to see the flame colour. Drop it in water to see if it floats and what colour bleeds. Taste it, at a risk. Or try it on a plant in the garden.
- **Confidence marks.** You add your own marks to labels and notebook entries, from "sure" to "no idea". The game never tells you if you are right until something happens.

## Goals and progression before the story

Until the story arrives, small requests give the sandbox a direction, and discoveries are the reward.

- **Knocks at the door.** A villager in ink silhouette asks for something: "my goat won't sleep", "the miller's cough". Each request has three or four acceptable answers. Payment is coins, seeds, rare cuttings or a tool.
- **Discoveries.** Woken virtues, named potions, identified plants and bred hybrids. The game never lists them. You write them down, and the world confirms or refutes you, for example when a plant's true name is revealed on delivery.
- **Mastery.** Purer and stronger versions of known potions. An elegant brew with fewer ingredients is worth more.
- **Resources.** Three numbers only, per your GDD: money, reputation and a third still to decide. Everything else is a physical object on your shelves. Coins buy seeds, pots and tools. No grinding and no timers.
- **The workshop grows.** Unlock the greenhouse, the cellar, the alembic and more shelves.
- **No failure state.** A poor delivery costs trust. The story will build on that later.

## Game feel checklist

Every touch answers within a twentieth of a second with sound, motion and, where it fits, a vibration. Each item is a box to tick in the build.

- [x] Springy stems: plants bend under the finger and wobble back.
- [x] Vibration ticks for grinding, chopping, the cork pop and the ladle scraping the pot.
- [x] Particles: water drops, soil crumbs, pollen, steam, bubbles, dust in light shafts.
- [x] Fluid colour swirl in the cauldron.
- [x] Liquid sloshes in a bottle when you tilt it, or when you tilt the tablet.
- [x] Light: the day moves through the window, a lantern at night, and potions that glow and light the room.
- [x] Ambient sound in layers: birds, rain on glass, fire crackle, bubbling.
- [x] Foley for every tool.
- [x] Music that adds an instrument as the brew gets close to working.
- [x] Small celebrations: a virtue waking, the first harvest of a species, a new hybrid sprouting.
- [x] Camera eases closer when you stir and back out when you stop. Swipe to move between garden and bench.
- [x] Every state shown by colour plus pattern plus sound.
- [x] Tablet comfort: landscape, both hands (one steadies, one acts), large targets, no tiny text.

## First prototype

The prototype answers one question: is growing and brewing fun for twenty minutes on your tablet with no story?

**What's in it**

- One landscape room: greenhouse corner on the left, workbench in the middle, cauldron on the right. Swipe to move between them.
- Six plants in three lookalike pairs, grown from genomes, each with at least three growth stages.
- Care: watering, moving pots to the light, pruning, harvesting by part.
- Preparation: knife, mortar and drying rack.
- Cauldron: the temperament plane, six virtues, fire, ladle, fluid colour, tasting.
- Time: go to bed, wake to the time-lapse.
- A blank notebook and handwritten labels. The game records nothing for you.
- Five door requests, each with several valid answers.

**How we judge it.** After a session on your tablet you want to try one more brew, you remember at least one discovery, and you never had to ask what to press.

**Order of work.** Each step ends with an installable APK for your tablet.

1. Technical base: Godot project, GitHub repo, an APK that installs on your tablet with one swaying plant.
2. Plants: genome growth, sway, touch, watering, light.
3. Cauldron: fluid colour, fire, ladle, the temperament plane, virtues waking.
4. Workbench tools.
5. Time, drying, labels and the notebook.
6. Door requests, then your first full playtest.
7. Art pass in the style you choose.

## Open questions

- [ ] GDD found in your Drive ("Jocs Potencials", last section) and folded into this doc.
- [ ] Which tablet: model, Android version, and do you use a stylus?
- [ ] Pick one of the five art styles, or a mix.
- [ ] Labels: handwriting, stamps, or both?
- [ ] How dark can mistakes get? Can a wrong potion seriously harm a visitor?
- [ ] Music: should I compose it, or will you bring a composer later?

* [ ] The third resource next to money and reputation: what is it?

## Playtest guide

Things to try on the tablet, room by room. Tick what works and comment on anything that feels wrong, slow or unclear.

- [ ] Glasshouse: hold a leaf to pick it, snip with the shears, tug a plant at its base to uproot it, water, turn a pot towards the sun, and brush pollen from one flower to another.
- [ ] Take the reading-glass from the left window and compare the stems of Lady's Lace and Widow's Lace.
- [ ] Hearth: drop herbs in the pot, feed the fire with logs and the bellows, and stir with the ladle (the view leans in). Tap the ladle to taste, then dip a bottle to fill it.
- [ ] Throw a leaf into the flames under the pot to see how it burns.
- [ ] Put a brew down in the crock for a few nights. Try the still (25 coins), and honey and spirit from the mantel.
- [ ] Shop: let a bottle go over a visitor, then read the notes on the mat the next morning. Buy seeds, bottles, honey and spirit.
- [ ] On fair days (every seventh day), buy from the pedlar's basket by the door.
- [ ] Letters by post: read the order from the mat, drop a bottle in the carrier's box by the door, and read the reply (with payment) the next morning.
- [ ] Drop a leaf in the glass of water on the hearth windowsill (a little left of the hearth); tap the glass to empty it. Hold a loose leaf still to taste it, carefully with the twins.
- [ ] Open a bottle's label and use the ✓ ? ✗ stamps.
- [ ] On a wet evening, pick slugs off the glasshouse plants before bed. On a fair spring or summer day, carry a ladybird from the lane to a pot with greenfly.
- [ ] When Bran or Agnes sends back E.W.'s thermometer or hydrometer, try it in the pot. After two weeks, lift a root-bound plant and set it back in fresh soil.
- [ ] When someone brings two pieces of a plant to be named, test them however you like, then hand one back (yes) or burn both (no).
- [ ] Dig up a whole meadow cap, take it down the trapdoor and bury it in a cellar tray. Come back three nights later.
- [ ] On a fair spring or summer day, watch the bees go out from the skep by the door, and tap it for a comb of honey. Gather seed in the lane and sow it: now and then it comes up as a cross.
- [ ] Drop a whole plant (roots and soil) in the pot and keep it at a gentle simmer. Watch the grey scum gather at the edges, then take the skimmer from its nail on the right of the fire and draw it slowly round. Try stirring hard instead and see the scum vanish back into the brew.
- [ ] Under the worktable: drop three sage leaves into a steeping jar, pour spirit over them from the mantel flagon, tap to cork, and give it a shake each day for a week. Then uncork it and draw some off with an empty bottle. Try a honey of chamomile flowers for a child's request.
- [ ] In the lane and by the river: pick wild plants and their twins, and peel willow bark with the shears (once a day). Dig a plant up and replant it in an empty pot, and root a sprig of mint or sage.
- [ ] In autumn, after rain: look for mushrooms by the river, and dig one up to see its foot.
- [ ] In winter, on a clear night: bank the glasshouse stove with a log at dusk.
- [ ] In the evening, someone may knock after dark.
- [ ] Find Mouse the cat and tap her.
- [ ] Settings beside the moon, the red ribbon index in the herbal, and the almanac by the hearth window.

## Build log

Each APK installs over the previous one and keeps your save.

| Version | What it adds |
| --- | --- |
| 0.1 | One living plant: sway, touch, watering, light. |
| 0.2 | The greenhouse: six pots in three lookalike pairs, a moving sunbeam, harvesting (hold a leaf, shears, pull to uproot), basket, seed packets, sleep with time-lapse. |
| 0.3 | The hearth: cauldron with live colour, fire and bellows, ladle and stirring, virtues waking, bottling, pouring potions on plants to test them. |
| 0.4 | Worktable: mortar and pestle, board and knife, drying pole. Blank notebook, handwritten bottle labels, saving. |
| 0.5 | The front door: visitors with requests, delivery, notes under the door next morning, coins and reputation, the old herbal, quick travel between rooms. |
| 0.6 | Tasting with after-effects, a layered score that responds to the brew, reactions between herbs. |
| 0.7 | Lion's Tongue and Wolf's Tongue, impure seed packets, greenfly, seed tin and bottle crate, tablet tilt. |
| 0.8 | Pollen brush and crosses: dust one plant's flower, touch another's, a pod sets overnight; harvest seed, sow hybrids with blended looks and virtues. |
| 0.9 | Painted bellows, moonlight through the glasshouse, and a deliberately miscalibrated temperament dial on the chimney with a herbal page about it. |
| 0.10 | The fermenting crock: pour a brew in, it deepens for five nights, sours into a cleansing vinegar, then moulds. Draw it off, tip it out, taste it with a fingertip. |
| 0.11 | Five new villagers, 30 requests, conditions on requests (avoid, mild, pure, aged), story threads that branch on earlier verdicts, moon phases on the sleep button. |
| 0.12 | The lane: a fourth room of wild plants in two rows that reseed overnight, Bear's Garlic and its lookalike May Lily, smelling a crushed herb, and plain seed papers you label yourself for anything you gather. |
| 0.13 | Honey and spirit on the mantel: honey soothes, sweetens and delays souring; spirit extracts cold, strengthens, preserves and flares near the boil. New keeps and sweet conditions; gifts of honey and spirit in good notes. |
| 0.14 | Weather: fair, rain or morning mist each day. Rain on the glass and across the lane, a greyer light, no sunbeam for the plants, one visitor only; mist in the lane until noon. |
| 0.15 | Seasons of 16 days with a painted lane for each, seasonal wild plants and die-back, glasshouse growth by season, snow and frost, seasonal recurring requests, a shelf to buy honey and spirit, reputation gates, and a fading needle trail on the dial. |
| 0.16 | Performance: leaves and spike flowers drawn through canvas transforms instead of per-point loops (redraw about 30× cheaper); bottles, packets, wood, bowl, slate and dial redraw only on change. |
| 0.17 | Painted glass flask, vial and jar, with the potion drawn behind the glass and clipped to each bottle's traced inside. |
| 0.17.1 | Fixes from a code review: stuck held objects when the paper opened, brew honey/spirit/reactions lost or replayed on reload, tolerant loading with a backup, crock level redraw, returned bottle positions, seed tin vs seed papers, season order at dawn. |
| 0.18 | Picking lore (dew, heat of day, pinching, moon lore true only for Widow's Lace), a herbal page of mixed true and false lore, truthful postscripts naming what was in a delivery, and a bonus for fine clean draughts. |
| 0.19 | Scrap pail and compost: scraps and failed brews rot in two nights; tipped on a pot it speeds growth and strengthens leaves, but harm put in carries into what grows. Taking more than a third of a plant in a day stresses it. |
| 0.20 | A copper still bought for 25 coins: pour a brew in, light the lamp, collect from the catching jar. Distillate keeps the outer-ring virtues (stronger), drops the inner ones and most harm. Fine specimens give off scent motes. |
| 0.21 | Two new lookalike pairs: Knitbone/Foxbane (binding vs heart-racing harm) and Mother's Daisy/Stinking Mayweed (gentle soothing vs mild harm), a daisy flower form, seed gifts from Agnes and Maud, and lane spawns. |
| 0.22 | Welcome letter from E.W.; eight second-wave requests (incl. a clear condition needing the still); fixes to still blending and compounding, compost taint, pail placement, plant stress counting, edge panning and weak-verdict conditions. |
| 0.23 | Riverbank: a fifth room past the lane, painted in four seasons. Brookmint and its lookalike Dumbmint grow on the bank, with Knitbone and the mayweeds. The old willow gives one strip of bark a day, cut with the shears: simmered hot it wakes cleansing (fever), steeped cool it binds. Night ambience: crickets in summer, wind in winter, an owl. The backup now includes the signing key. |
| 0.24 | Fair days: every 7th day the pedlar's basket sits by the shop door with three blue packets; pedlar seed comes up as the lookalike 40% of the time (the seed man's: 20%). New pair sold only by the pedlar: Saffron Crocus (vigour, warming) and its poison twin the Naked Lady; the tell is red threads vs yellow stamens. Transplanting whole plants into empty pots; mint and sage root from fresh sprigs. The glasshouse view changes with the season, and the seasonal tint is gentler. Brook ambience. Five new requests (fever, lamb, scribe, weir, gout). Review fixes: replanting no longer refills picked leaves; a tap no longer replants; rain and fog are now as dense by the river as in the lane; bark visuals. APK down from 74 MB to 43 MB (lossy backgrounds). |
| 0.25 | Settings card from a mark beside the moon: music, sounds and vibration, kept in user://settings.cfg so they survive a new game; music and other sounds are on separate audio buses. Contents ribbon in the herbal that jumps to any of its 36 pages. A village letter at the turn of the year with a count of visits and outcomes. |
| 0.26 | Mushrooms: Meadow Cap (vigour broth) and the deadly White Angel come up on bare verge spots overnight in autumn, more often after rain or mist (river 30%, lane 12% per spot), and rot the next night. The tell is gill colour and a cup at the foot, seen only when dug up. Mushrooms are leafless, cannot be potted, and the brush ignores them. Mouse, the house cat: four spots chosen by hour, weather and season, walks off if the hour changes while you watch, and purrs when tapped. Test saves can now be redirected (SIMPLES\_SAVE) so tests can run in parallel. |
| 0.27 | Knocks after dark: three dusk-only requests (lambing in spring, a hard birth, a squall in autumn or winter) come at day\_t 0.88–0.97 on about half of evenings. If you go to bed without answering, the request is marked missed (−1 reputation), a note arrives in the morning, and it never returns. Storms: 35% of summer and autumn rain days, with heavier rain, lightning flashes scaled by room, and near or far thunder with a haptic buzz. The test runner now runs two lanes in parallel. |
| 0.28 | Winter frost: clear or snowy winter nights damage tender kinds (Bell, Lion): 45% of leaves cut and stress applied, and seedlings die, unless the glasshouse stove was banked with a log at day\_t ≥ 0.6. There is a dusk warning and a morning note, plus a herbal page. Four thread requests: tam\_bess, tam\_baby, wil\_courage, pip\_dame. Second review fixes: basket moved into the door view and only marked seen when on screen; purchases on release; packet scale and hit order; the cat yields to leaf picking and drags turn into pans; frost checks banked() rather than burning(); the dusk roll is saved; settings path isolated per test save. |
| 0.29 | Loupe: a brass glass on a nail in the glasshouse. A SubViewport shares the main World2D, and a 2.6× Camera2D renders the real vector plants under the lens; the loupe hides itself with a visibility layer. Burn test: a herb dropped into the flames under the pot gives a species-specific flame colour and line (Genome.FLAME); twins differ. Small celebrations: a glint on the first pick from a raised plant, and a new cross announced when it comes up. The candle PointLight2D lights the hearth room at dusk, and potions with an awake virtue cast a coloured light. Withered loose herbs crumble overnight. Monkey test (random input through \_unhandled\_input, with sleeps and reloads) passes; the game-feel checklist is updated. |
| 0.30 | Procedural butterflies (four kinds) outdoors on fair spring and summer days; they visit flowering wild plants and flee from fingers. A wall almanac in the hearth room shows the season's 16 days, today, past days and fair days. A how-to note on the shop counter. Price tags size to their text. A playtest guide was added to this doc. |
| 0.31 | Letters by post: five "post": true requests (abbey, captain, steward at reputation 3+, apothecary, high farm). From day 5 there is a 30% morning chance of an order letter. Reading it opens the order, which stays tucked in a painted carrier's box by the door. A bottle dropped in the box is judged like a visitor's. The reply the next morning carries the coins, paid when read. An order lapses after 4 days as missed (−1). Requests.next() gained a post filter. |
| 0.32 | Birds: a robin and up to three sparrows on the lane and river path, on fair or misty days. They stand, peck and hop, and take flight from a finger within 280 px or the cat within 360 px, landing somewhere else 15–40 s later. Winter leaves only the robin. New requests: post\_vintner and post\_holt by post, wat\_mushroom at the door. Mail notes on the mat now have a rect hit area. Fixes from code review #3. |
| 0.33 | Art pass: painted seed packets (cream, the pedlar's blue, a kraft twist for wild seed), with the sketch and name drawn over them. Also a painted split log for firewood and for the logs on the fire (they char as they burn), and a painted notebook. New water test: a tumbler on the hearth windowsill (Genome.WATER). A herb dropped in floats or sinks and slowly tints the water; some twins differ there and some don't; tap the glass to empty it; it survives save and load. New taste test: hold a loose herb still for 1.6 s and a ring fills. Twins with harm (bane 0.25 or more) blur the screen for 20–45 s and take up to 0.1 of the day. Sureness stamps (✓ ? ✗) in the label editor, the notebook and the herbal; they are saved as ordinary strokes. Five second-chance requests after bad outcomes: tam\_home, maud\_resit, pip\_grandfather2, wat\_flock, wil\_steward. New herbal page: "The glass on the sill". |
| 0.34 | Crash fix: a rare segfault in the audio mixer thread, caught under gdb as a use-after-free while copying a bus name. It was caused by setting volume\_db on playing loops every frame. New Snd.set\_vol only sets a volume when it changes by more than 0.15 dB, and pauses loops below -58 dB (music stems are never paused, so they stay in sync). Before the fix 5 of about 30 monkey runs crashed; after it 0 of 12. Slugs: at dusk (day\_t 0.72) on rain, mist or storm days, 40% of pot plants get 1–2 slugs; overwatered pots (moisture over 0.95) get them on dry days too; lane and river plants also get some; none in winter. Tap a slug to pick it off; any left eat one leaf each at dawn. Ladybirds: 1–2 on wild plants on fair spring and summer days. Carry one on a finger to a plant with aphids and it eats one every 2.2 s, then leaves. |
| 0.35 | Instruments as gifts. A request can now carry "tool" and "tool\_note" fields, and each tool is given only once: bran\_burn and bran\_heat give the thermometer; agnes\_bag, post\_apothecary and post\_vintner give the hydrometer. Both are painted and hang on the chimney breast. Dragged into the pot, the thermometer column follows brew.temp, and the hydrometer's surface line follows brew.conc (blue about 0.2, yellow about 0.45, red about 0.9). An instrument goes back to its nail if the pot empties. Root-bound pots: after 14 nights roots coil on the soil and creep out under the pot, and richness drops to 45%. Pot.fill() on sowing or transplanting resets the count. New herbal page "Pots:". Fixes from code review #5: slugs placed only on visible stems, visitors cleared when a plant is uprooted or frost-killed, edge-pan for held instruments, in-pot instruments checked after the ladle, ambient crossfade starts from the real volume, notes on the herbal's blank page carried over when pages are added, slug day saved. |
| 0.36 | Specimen requests: eight door requests carry a "specimen" field (pick, good, kind, n): jory\_garlic, pip\_carrot, maud\_tea, wat\_ring, hob\_bells, agnes\_comfrey, wil\_mint, tam\_sage. The visitor leaves two pieces of one twin, chosen 50/50, at their feet. garden.make\_specimen poses an off-screen plant and picks a leaf, a flower, a flowering sprig, or the whole plant. Handing a piece back means yes; destroying every piece means no. Answers map to good, harm, good\_no and wrong. A visitor won't take a bottle. Pieces are tagged in prep so they are found again after a reload; left unanswered overnight, they go home with the visitor. Writing pass from a continuity review: Wil's introduction, post\_steward no longer names Wil, harm notes softened, no honey for the newborn, mild and pure flags fixed, "missus" removed, and no P.S. on letters, animal notes or specimens. Herbal: Lady's Lace stem is hairy and never spotted; White Angel has "little" to be done after. |
| 0.37 | The cellar: class Cellar extends Lane, laid out past the river at world\_w + 800. A painted background, plus a painted trapdoor on the hearth floor at (1260, 1128). Going down or up fades through black; while in\_cellar the camera is clamped to the cellar, and in\_cellar is saved. A whole, sound fungus buried in one of three trays gives caps of the same species after 3 nights, for 3 flushes. Caps rot after 2 nights, and a picked cap empties its slot. Underground you hear almost no rain or thunder and no crickets. New herbal page "The cellar:". Performance: settled plants that nobody is touching pose and redraw every other frame, staggered between plants. Headless glasshouse plant cost fell from about 5 ms to about 1 ms per frame. Fixes from code review #6 are included. |
| 0.38 | Herb requests: four door requests carry a "wants" field (species, kinds): hob\_broth (meadow cap), pedlar\_saffron (crocus flower), agnes\_leaves (knitbone) and jory\_ramsons (Bear's Garlic). Hand a herb over to the visitor. The right species in an accepted kind, fresh (0.45 or more) and not dried, gives good; limp gives weak; its twin gives harm; anything else gives wrong. They pay on hand-over and won't take a bottle. |
| 0.39 | Bees: a painted straw skep by the cottage door. On fair spring and summer days, between mid-morning and evening, seven bees fly out to open lane and river flowers and back, with a hum. Tap the skep for a comb of honey (to the mantel) once every seven days in spring or summer; in autumn and winter they keep their store. Overnight, 22% of open wild flowers set seed from what the bees carried, and 18% of those are crosses with another species. Cellar: drips, and no owl or crickets underground. New herbal pages: "Small helpers, small thieves" and "Bees". Safer saves: each save is written to a spare file and moved into place; a damaged save falls back on the copy kept at the last good load, and that copy is no longer overwritten by the damaged one. |
| 0.40 | Scum and the skimmer. Muck in a brew (soil on whole plants 0.25, mushrooms 0.12, sprigs 0.03, fine-ground bits up to 0.05, dried dust 0.02, curdling, a long hard boil) now rises as brew.scum at a calm simmer (0.06 per second times the simmer and the calm). Hard stirring (vortex over 1) or a rolling boil beats it back in. It is drawn as grey froth patches that come up in the middle, drift to the wall and ride the swirl. E.W.'s brass skimmer (painted) hangs on a nail on the right of the chimney breast. Drawn slowly across the brew (under 2.6 liquid radii per second), its dish lies flat and lifts the scum within reach, up to 0.22, taking a little brew with it. Faster, it only stirs. On release it flicks its load into the fire, or into the scrap pail when held over it. A bottle carries impurity plus scum; it looks cloudy with lees in the bottom. A good verdict with impurity of 0.3 or more becomes weak, with a postscript about the scum (instead of the herb P.S.). The crock settles impurity by 45% a night. Tasting notes scum and grit. New herbal page: "The scum". Saves: a damaged save falls back on the backup, and the backup is no longer overwritten by the damaged file. |
| 0.41 | Steeping jars. Two painted glass jars with corks stand under the worktable. Herbs dropped at the mouth go in (up to 8 pieces). Spirit or honey held still above an open jar pours in (half a jar measure for each store measure; a full jar holds 0.9). Tap a jar to cork or uncork it, or tap its paper label to write on it. Three quick changes of direction while it is held shake it. Each night a corked jar draws its herbs out by 1/7 when it was shaken that day, otherwise 0.35/7; honey draws at 0.6 times that. Three unshaken nights in a row cloud it (+0.12 impurity a night). Left open, it loses 30% of its spirit a night and gathers dust. Its content is a Brew with no water: the parts are drawn out by ext, the spirit tincture is strong and keeps, and herb honey is reckoned as taken in two parts warm water, so it is gentle, sweet and keeps. Soil settles out over the nights. An empty bottle held in an open jar's mouth draws it off (a jar fills about 3 bottles). Release a jar over the pail to tip it out. New herbal page: "Steeping". Jars are saved. |

## The brewing model as built

- The temperament plane runs roughly from -3 to 3 on both axes: heat one way, moisture the other.
- Each quadrant holds two virtues: an inner ring (0.6 to 2.0 from the centre) and an outer ring beyond it. Cold-wet: soothing, then sleep. Hot-dry: cleansing, then courage. Cold-dry: binding, then clarity. Hot-wet: warming, then vigour.
- A virtue wakes when the brew sits in its zone and its strength (what has dissolved, divided by the water) passes a threshold.
- Levers: the ingredients set the base. The fire pushes it hotter. Water makes it wetter and weaker. Boiling down makes it drier and stronger. Stirring sunwise or widdershins turns it around the centre, up to about 75 degrees.
- Preparation: grinding and chopping speed extraction, drying adds strength and dryness, wilted herbs lose strength, and flowers spoil in a hard boil.
- Harm from the bad twins is always active. An awake cleansing virtue cancels part of it, and boiling Widow's Lace hard smokes most of its harm away.

## The village as built

Fifty-eight requests from ten villagers arrive up to two a day, earliest-due first (some only in their season, a few only after dark); a thread's next request comes only if the earlier one went a certain way, a few nights later. Conditions are written into the visitor's words, never as rules.

| Condition | Written as | If you miss it | Reputation |
| --- | --- | --- | --- |
| avoid | "nothing to make me drowsy" | crossed | −2 |
| mild | "he's very old", "she's only little" | too strong | 0 |
| pure | "nothing with harm in it" | harm, at any trace of bane | −3 |
| aged | "one that's been put down a while" | fresh: it turns in the bag | −1 |
| clear | "clean as rain, no colour in it" | cloudy: sent back | 0 |
| after dark | a knock at dusk: "sorry to knock so late" | missed, if you go to bed without answering; it never comes again | −1 |

Two more conditions arrived with honey and spirit: **keeps** ("one that keeps": three nights in the crock, a spirit tincture or a thick honey syrup, else *fresh*, −1) and **sweet** ("they spit out anything bitter": it needs honey, else *bitter*, −1). Spirit counts as harm for anyone the request marks as frail.

Reputation now matters: Agnes waits for 4, Wil for 2 and Bran for 1, and below −3 only one visitor comes a day. Seasonal troubles recur each year, and no trouble returns within six days.

Without a condition the verdicts stay good (+2), weak (+1), wrong (−1) and harm (−3).

## Next

- Your notes from the first sessions on the tablet.
- The third resource, still to decide.
- Seasons and weather that change what grows and what the village needs: done (seasons, rain, mist, snow, storms, the river, autumn mushrooms, fair days). frost and the banked stove cover the glasshouse in winter. Birds came in 0.32.
- More threads, so that a villager's story can end well or badly (0.33 added five second chances after bad outcomes).
- Plant tending from the GDD done: slugs on wet evenings and ladybirds for aphids (0.34), root-bound pots (0.35), the cellar (0.37), bees (0.39). Next on the bench: scum and a skimmer, then steeping jars and the brass scale.

## Redesign after the first playtest (starts Wednesday)

Albert's notes from playing 0.41, and what was decided:

- **Art style:** not this one. Before any rebuild, render one scene in 5–6 very different styles and put them on a single page to choose from. Candidates: clean ink line with watercolour, flat paper-cut, hi-res pixel art, two-tone woodcut herbal, bright cel-shaded backgrounds, a soft 3D diorama.
- **Speed:** the game runs slowly. Fewer, self-contained rooms and a simpler art style should fix most of it. Profile on the tablet afterwards.
- **Tutorial:** guide the first potion step by step with a pointing hand: pick leaves, put them in the pot, stir until the steam turns, bottle it, sell it. After that, each day unlocks one new thing with a short hint, as PotionCraft does. Start with very few plants.
- **Money:** start with a purse (about 20 coins) and some free seeds, so nothing early costs money you don't have.
- **Four rooms, switched with buttons and a quick puff**, with no dragging between them:
  1. Indoor plants, plus first preparation such as drying leaves.
  2. The Workshop: preparation and the cauldron.
  3. The Garden: outdoor beds, and foraging as walks.
  4. The Shop.
- **Each room stands on its own:** whatever you harvest or prepare goes into a stock that is waiting in the Workshop, and filled bottles wait on the Shop shelf.
