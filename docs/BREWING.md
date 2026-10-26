# How a potion is made: the witch's version

> **Superseded (26 October 2026)** for the brewing mechanics by `ALCHEMY.md`, which follows Albert's design: four hidden elements per plant part, six processes, three Ingredients triangulated on the Alchemy Table (now 25 × 25, in 24 regions), and a cauldron skill game. The darkness, the choices at the door and the plants below still stand.

*26 October 2026. Replaces the first, medicinal draft of this file (it is in git history). Decided by Albert today: witch and alchemist magic, not medicine; the game may go fully dark, with life-or-death choices, like Papers, Please; a chart of the four elements; traditional witch plants. Being tried on paper first: `docs/paper_test/witch_night.pdf`.*

## 1. The idea in four lines

- The cauldron's brew sits on a **map of the four elements**: Fire up, Water down, Air right, Earth left.
- **Every plant pushes the brew** toward one or two elements. Wherever the brew stops is the magic you made.
- Mild magic lies near the middle, strong magic far out, and the darkest magic in the corners where two elements meet.
- People come to the door at night and ask for magic. What you brew for them, and whom you turn away, decides who lives.

## 2. The map

| | Mild (1 to 2 steps out) | Strong (3 to 4 steps out) |
|---|---|---|
| **Fire** (up) | Courage | Fury |
| **Water** (down) | Sleep | Compulsion: love, obedience, forgetting |
| **Air** (right) | Silence: soft steps | Invisibility |
| **Earth** (left) | Warding | Binding: curses that hold |

| Corner (3 or more steps in both) | Magic |
|---|---|
| Fire and Air | Flight (the witches' flying ointment) |
| Air and Water | Glamour: wear another face |
| Water and Earth | Death |
| Earth and Fire | Blight: rot and plague |

The square names and effects can grow later. The structure stays: four arms, two strengths each, four dark corners.

## 3. The rules

1. **The brew starts in the middle.** Each handful of a plant pushes it, for example "Air 3" means three steps toward Air. Where it stops after the last handful is the potion.
2. **The dark diagonal.** The squares where two elements are exactly balanced, near the middle, curdle the brew if it ever stops there. This is why the **order** of adding matters.
3. **The edge.** A brew pushed off the map boils over.
4. **Poison** (☠) is separate from the map. Some plants carry it. One skull and the drinker falls ill; two or more and the drinker dies. That is sometimes the point.
5. **The hearth** gives one small nudge per brew: water (Water 1), salt (Earth 1), a hard boil (Fire 1), or stirring to a froth (Air 1).
6. **Processes change a plant's push,** each with an elemental logic. The paper test uses only the first one:
   - **Distil:** the earth in it rises into air (its Earth becomes Air), and its poison stays behind in the still.
   - Later, for example: **Dry** (the water goes out of it: it loses its Water push); **Roast** (fire goes into it: Fire +1); **Grind** (it gives up everything: its push doubles, easy to overshoot).
7. **The pantry is shared across the night.** What you spend on one visitor, the next one can't have.

## 4. What wasn't fun in the first system, and the fix

| Problem in the first draft | Why it kills the fun | The fix |
|---|---|---|
| The brew's place was an **average** with fractions and a rounding rule | Arithmetic, not magic; you lost to a rounding edge | **Pushes add up.** You move a coin. No arithmetic at all |
| Two separate ledgers: virtue **points** and **position** ("present but asleep") | Hard to hold in your head; Albert couldn't follow it | **One thing only: where the brew stops.** The map region is the magic |
| A dozen small rules (stages, degrees, overlap rings, temperate cross, rounding) | No single picture to hold on to | **A painted map** carries the rules; the player just looks |
| **Medicine** (coughs, cuts) | Worthy, not exciting | **Witchcraft:** invisibility, compulsion, flight, death |
| Plenty of stock; **hundreds of solutions** per order | No tension, no reason to think | **A scarce, shared pantry,** checked with a solver so that serving everyone is impossible without poison |
| Processes as stat changes ("moisture −1") | Rules to memorise | **Each process has elemental sense:** distilling lifts earth into air and leaves poison behind |
| Free corrections at the cauldron | Water, water, a weed, and you have a love potion | **One nudge per brew** |
| Orders were puzzles with right answers | No stakes; nothing to regret | **Visitors with hidden truths.** You learn the consequence the next morning, like Papers, Please |
| Success was the only goal | No hard choices | **Silver for the tithe, and whispers (✶) in the village.** The kind choices don't pay, the paying ones hurt someone, and too much talk brings the torches |

## 5. In the 3D Lab

- **Seeing the brew.** The brew's colour is its region's colour. An instrument (numbers and writing are allowed now) shows exactly where it stands: a brass elemental compass on the hearth, with a bead that moves as you add things.
- **Harvesting** with shears, fingers, knife and trowel, as before. The part you're about to take lights up, and goes into your pouch. Different parts of one plant push differently: Mandrake's root is not its leaf.
- **Processes** at the still, the drying strings, the roasting pan and the mortar change the push.
- **The cauldron.** You add handfuls in order and watch the colour shift. The hearth nudges are real actions: ladle in water, throw salt, work the bellows, whisk to a froth.
- **The night.** Knocks at the hatch, a few visitors, one shared pantry, the tithe and the whispers. Morning notes tell you what you did.

## 6. Keeping it fresh night after night (Papers, Please's lesson: the rules change)

- **The moon.** At full moon Water pushes one further; at the dark moon the dark diagonal grows.
- **The seasons** change what the greenhouse and the foragers bring.
- **Twins.** A plant that looks like Mandrake but pushes toward Blight. You can only tell by testing, or by cost.
- **Unknown plants.** A forager brings something new. You learn its push by trying it, and you write down what you learn.
- **Recurring people** whose stories carry on from night to night: Jory's hatchet, Anselm's lists, Lady Isolde's patronage.
- **A larger map** later, with new regions at the edges for master witches.

## 7. Open questions

1. **Is moving a coin fun,** or too easy? The paper test will tell. If it's too easy, the next lever is shaped pushes (a plant that moves the brew in an L or a curve) or a smaller pantry.
2. **The three stakes:** silver, whispers, and conscience. Is that the right set? It may be where the "third resource" from the original GDD lives.
3. **Should a potion's effect depend on its exact square,** for example Invisibility for an hour at 3 steps and a whole night at 4? This is depth for later.
