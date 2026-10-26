# The Alchemy Table, the six paths and the cauldron

*26 October 2026. For Albert's review. Built on Albert's design of the same day: plant parts carry four hidden element values; six processes each keep two elements; three Ingredients are triangulated on the Alchemy Table (first 20 × 20, now 25 × 25: see section 0), where every square holds a potion (or nothing) to discover; the cauldron is a skill game that sets the odds. This replaces the brewing rules in `BREWING.md` (the coin-on-a-map system).*

*Status of each part: **decided** = Albert said so; **proposal** = for him to judge.*

## 0. Decided after the reviews (26 October 2026)

### The Table: 25 × 25, in 24 regions of magic (second review)

![The Table](../art/alchemy_table/6_table25.jpg)

- **Size:** 25 × 25 squares. Columns are lettered **A–Y** from the Earth edge; rows are numbered **1–25** from the Water edge. The middle square is **M13**. A place is written like *N·16*.
- **Regions:** the grid is cut into **5 × 5 regions of 5 × 5 squares**. That makes **24 regions of magic** around an **empty centre, Prima Materia**: too little magic there for anything to take form.
- **Every potion is one single square.** Most squares are empty, and that's intended.
- **About 72 potions:** 3 per region on average (Albert, second review). They're proposed, region by region, in `REGIONS.md`.
- **Incense (suffumigation) is how potions are found.** It shows which squares in its patch hold something, and something about it. Finding a new potion is meticulous work, not luck.
- **The Table is design 2:** a brass, astrolabe-like instrument. The region names are engraved on it; the potions inside them are not.
- **Two rings of regions:**
  - The **inner ring** holds eight common magics, the ones a village asks for.
  - The **outer ring** holds sixteen great and terrible ones, much harder to reach.

### The 24 regions (names are a proposal; the full write-up is in `REGIONS.md`)

The map's logic: Fire up, Water down, Air right, Earth left.
- The four **arms** (straight out from the centre) are the pure elements at full strength.
- The four **corners** are two elements at full strength together: the darkest magic.
- The other outer regions **blend** an arm with its neighbouring corner.
- The inner ring is the same compass at a gentle strength.

| | Earth side | | | | Air side |
|---|---|---|---|---|---|
| **Fire** | **Blight** · rot, murrain, plague | **Madness** · fevers of the mind | **Fury** · rage, fire in the blood | **Passion** · desire, lust | **Flight** · the witches' ride |
| | **Stone** · iron skin, petrifying | *Strength* · vigour, endurance | *Courage* · a bold heart | *Fortune* · luck at dice and market | **Storms** · wind, hail, lightning |
| | **Curses** · hexes, the evil eye | *Warding* · against harm and spirits | Prima Materia · nothing takes form | *Silence* · soft steps, closed mouths | **Invisibility** · unseen |
| | **Fertility** · wombs and fields, opened or shut | *Healing* · fevers, wounds, mending | *Sleep* · rest and dreams | *Allure* · beauty, charm | **Illusion** · mist and false sights |
| **Water** | **Death** · the last sleep | **Necromancy** · the dead speak | **Compulsion** · love, obedience, forgetting | **Prophecy** · true dreams, scrying | **Shapeshifting** · another face, another body |

*Italic* = inner ring (8). **Bold** = outer ring (16): the arms Fury, Invisibility, Compulsion and Curses; the corners Flight, Shapeshifting, Death and Blight; and eight blends.

The data is in `unity/Assets/Simples/Data/regions.json`, and the drawing script is `tools/alchemy/table25.py`.

### Drawing on the Table by hand (proposal)

![A brew on the Table](../art/alchemy_table/7_table25_brew.jpg)

1. **Tokens.** A made Ingredient comes with its square stamped on its brass token (*Fern, fermented: V·14*). Set it down and it clicks into that exact point.
2. **The halving compass.** Open it across two tokens and press: a nail goes in at their exact middle.
3. **Silk threads.** Run a thread from the third token to that nail. Do the same for a second pair. **The two threads cross at the potion.**

In the example, Wolfsbane calcined (F·20), Vervain decocted (M·15) and Fern fermented (V·14) land on **N·16, in Courage**. That's inside the patch where incense had shown something.

Later instruments:
- a **2 : 1 proportional compass**, which shows the third-ingredient window;
- a **trigon** that finds the centre in one move, as a late-game convenience.

### Reach and growth

- **No repeated Ingredient** in one potion.
- **Growth:** a later tool **doubles** one Ingredient's elements. A doubled token may lie beyond the grid, in the open rings around it. That's how the outer regions are reached. This replaces the "spread" proposal, which is dropped.
- Checked over all 34,220 brews of the ten prototype plants:

| | Inner ring reached | Outer ring reached | Brews landing in the empty centre |
|---|---|---|---|
| Plain plants | 195 / 200 squares | 44 / 400 | 40% |
| One Ingredient doubled | 200 / 200 | 269 / 400 | 22% |
| Two doubled | 200 / 200 | 387 / 400 | 15% |

So:
- Early in the game, the eight common magics are open and the outer ring is barely touched.
- The doubling tool opens it up.
- A random brew lands in the empty centre 40% of the time, which is why careful aiming matters.

(The first review's size check, 21 / 27 / 33 squares a side, is in this file's git history.)

### Decided at the first review

- **Triangulation is option B,** the centre of the triangle, found with the brass tools.
- **Players do it by hand.** An Ingredient's exact place is known only once it has been made. Before that, the plant's element words guide which path to try. Brewing at random is still allowed.

## 1. The Table (decided)

- **Map:** Air to the right, Earth to the left, Fire up, Water down. The grid is 25 × 25 squares (it was 20 × 20 before the second review); each square is one unit of element.
- **An Ingredient** is a plant part plus one of the six processes. It sits at one exact point (to the decimal): the two elements the process keeps give its two coordinates.
- **Opposites cancel.** A process that keeps Fire and Water lands on the vertical axis at *Fire − Water*. Air and Earth give the horizontal axis.
- **The potion** lands at the **centre of the triangle** of its three Ingredients, which is their average. It's found with Albert's compass circles: each pair of circles marks the middle of a side; a line from each token to the opposite middle; the three lines meet at the potion. See the film `Simples-circles-explained.mp4` for why this point, and not the one where the circles' own lines meet.
- **The third-ingredient window.** With two tokens down, the Table can show the small window where the third must go to land on a chosen square.
- **No repeated Ingredient** in one potion. The same plant prepared two different ways counts as two different Ingredients. That's an assumption: Albert, say if not.

### Aiming with rough words

With only the five words (very low, low, average, strong, very strong), a player aiming at a square hits it exactly **57%** of the time, and always lands on it or a neighbour. That's checked over 200,000 simulated brews, on the 20 × 20 Table. The exact-number instrument later makes aiming precise. Since every Ingredient's square is stamped once it's made, rough words only matter when choosing what to make.

## 2. The ten prototype plants (proposal)

One magical part each, traditional witch plants, with values spread so their Ingredients cover the whole Table. The data is in `unity/Assets/Simples/Data/plants.json`; the checking script is `tools/alchemy/plants.py`.

| Plant | Part | Fire | Water | Air | Earth |
|---|---|---|---|---|---|
| Mandrake | root | 2.2 (very low) | 7.4 (strong) | 1.3 (very low) | 9.1 (very strong) |
| Henbane | seed | 5.6 (average) | 2.4 (very low) | 7.8 (strong) | 3.1 (low) |
| Belladonna | berry | 1.7 (very low) | 8.8 (very strong) | 4.9 (average) | 4.2 (low) |
| Wolfsbane | root | 6.9 (strong) | 2.8 (very low) | 1.9 (very low) | 7.2 (strong) |
| Mugwort | leaf | 2.9 (low) | 6.6 (strong) | 6.2 (average) | 2.0 (very low) |
| Vervain | flower | 5.1 (average) | 3.3 (low) | 4.4 (low) | 5.8 (average) |
| Rue | leaf | 7.4 (strong) | 1.6 (very low) | 3.0 (low) | 5.0 (average) |
| Yarrow | flower | 8.9 (very strong) | 2.1 (very low) | 4.6 (low) | 3.5 (low) |
| Fern | seed | 1.4 (very low) | 3.9 (low) | 9.3 (very strong) | 1.2 (very low) |
| Hellebore | root | 4.7 (average) | 5.2 (average) | 1.8 (very low) | 8.6 (very strong) |

Ten plants make 60 Ingredients and **34,220 possible potions** (three different Ingredients each).

## 3. The six alchemical paths (proposal)

Each process keeps two of a part's four elements. Its name comes from real alchemy, and the element logic matches the operation: distilling lifts vapour (Air) out of liquid (Water); calcining burns a thing down to its ash (Fire and Earth); and so on.

| Path | Keeps | Where it sends an Ingredient | Station |
|---|---|---|---|
| **Calcination** (burning to ash) | Fire + Earth | up and left | crucible in the coals, bellows, tongs |
| **Fermentation** (the warm, living rot) | Fire + Air | up and right | crock by the hearth, its lid, honey |
| **Distillation** (vapour from liquid) | Water + Air | down and right | the alembic, its cooling head, receivers |
| **Trituration** (wet grinding) | Water + Earth | down and left | mortar and pestle, a dropper of water |
| **Decoction** (boiling: fire against water) | Fire − Water | straight up or down, on the axis | pot on the trammel over the fire |
| **Sublimation** (the fixed made volatile: air against earth) | Air − Earth | straight left or right, on the axis | the aludel: a glass with a cold lid over heat |

The two axis paths (Decoction, Sublimation) are the **precision tools**: they move an Ingredient along a single line.

### Difficulty (decided)

Every minigame lasts about 10 seconds, at a difficulty you choose:

| | Components in | Ingredients out | Feel |
|---|---|---|---|
| Easy | 2 | 1 | wide margins, forgiving |
| Medium | 1 | 1 | |
| Hard | 1 | 2 | narrow margins, fast; failure loses everything |

### Three minigame ideas for each path

**Calcination (crucible)**
1. **White heat.** The crucible glows dull red, then cherry, orange, yellow, white. Pull it out with the tongs while it's white: a short window. Too early it isn't done; too late it cracks. *Timing.*
2. **The bellows' breath.** Pump the bellows (drag up and down) to hold the glow inside a band while the coals flare and fade on their own. *Steady control.*
3. **Crust.** As the herb chars, dark crust spots bloom on it. Break each with the iron rod before it seals, faster and faster. *Aim and reflex.*

**Fermentation (crock)**
1. **Burp the crock.** Pressure builds: the lid rattles, bubbles climb. Lift the lid at the peak, over several cycles. Too early wastes it; too late, the lid blows. *Timing a rhythm.*
2. **Keep it warm.** Slide the crock nearer to or further from the fire to keep the fizz steady while the fire changes. *Control.*
3. **Feed the must.** When the bubbles slow, drip honey. Each drop revives it; too much smothers it. *Reading the cues.*

**Distillation (alembic)**
1. **Catch the heart.** The drops run cloudy (the head), then clear (the heart), then oily (the tail). Swap the receiving flask in at the clear and out at the oily. *Two timed clicks.*
2. **Cool the head.** The still's head warms up. Pour cold water on it to keep the drip in step with a ticking sand-glass. *Rhythm and control.*
3. **Seal the joints.** Steam escapes from the clay joints. Pinch clay onto each leak as it appears. *Reflex.*

**Trituration (mortar)**
1. **Steady circles.** Grind with mouse circles at a steady speed: too fast spills, too slow cakes. The paste shows your evenness as streaks. *Gesture and rhythm.*
2. **The right wetness.** Grinding dries the paste. Add water drop by drop to keep it glossy, not crumbly and not sloppy. *Control.*
3. **Hard bits.** Gritty lumps surface; crush each with a sharp stroke right on it. *Aim.*

**Decoction (pot)**
1. **The simmer.** Raise and lower the pot on the trammel to keep the bubbles at "fish-eyes", never a boil-over, while the fire breathes. *Control.*
2. **Down to the mark.** The level sinks as it boils; take it off exactly at the scratched line. It slows as it nears. *Timing.*
3. **Skim.** Scum rises in patches. Sweep each away with the skimmer before it sinks back. *Aim and sweep.*

**Sublimation (aludel)**
1. **Hot below, cold above.** Two controls at once: the bellows heat the bottom, a wet cloth cools the lid. Keep both in their bands. *Two hands.*
2. **Scrape the flowers.** Crystals (the alchemists called them "flowers") grow on the cold lid. Scrape each at full bloom before it falls back into the heat. *Timing and aim.*
3. **Tap the glass.** The vapour clings; tap the glass in the rhythm the trembling vessel shows. *Rhythm.*

**My favourites** (one per path, for variety of skill): White heat, Burp the crock, Catch the heart, Steady circles, The simmer, Hot below / cold above. Together they cover timing, rhythm, two-handed control, gesture and steady control, so someone bad at one kind can lean on paths that use another, as Albert wanted.

## 4. The cauldron (proposal)

Each potion has a **parametric** routine: its area of the map sets the style (Fire potions want fierce heat and short stirs; Water potions slow swirls and a low flame), and each potion adds a twist. So what you learn carries over between related potions, and difficulty grows toward the rim. Stronger potions (medium, strong) make every margin tighter.

### Five options

**A. The wandering brew.**
- The cauldron's surface mirrors the Table. As it cooks, the brew's true point drifts away from its square.
- Four hearth actions push it back: the bellows toward Fire, water toward Water, whisking toward Air, salt toward Earth.
- Hold it inside its square long enough.
- Drift speed and gusts come from the potion's area.
- *For:* it's the Table brought to the fire, and easy to read. *Against:* it feels more like steering than cooking.

**B. Fire, swirl and body.**
- Three linked systems:
  - **heat**, read by the bubbles: still, pearls, fish-eyes, rolling;
  - **swirl**, read by the vortex and the foam;
  - **body**, read by the steam and the sheen.
- They pull on each other: heat thickens the brew; stirring cools it; water thins and cools.
- Each potion has target bands that change across a few phases.
- *For:* real cooking, many cues, deep mastery. *Against:* the most to learn.

**C. The paternoster.**
- Each potion has a short sequence (add, three sunwise stirs, wait for fish-eyes, two pumps...) done in time with the pot's bubbling.
- Cues show what comes next.
- You learn each potion like a song.
- *For:* memory and mastery. *Against:* little room to improvise.

**D. Reading the signs.**
- No gauges. The brew throws up signs (a foam crown, a green wisp, a sudden hiss), each of which needs one particular action within a second or two.
- *For:* tense and alive. *Against:* it can feel like whack-a-mole.

**E. Three phases.**
- **Raising**: heat only, as in B.
- **Adding**: time each Ingredient's moment.
- **Setting**: hold the brew in its square, as in A.
- *For:* variety within one brew, and the Table's square is the finale. *Against:* the longest.

**My recommendation: E, using B's three systems** for the cooking and A's hold for the last few seconds. The cooking feels physical, and the finale ties the cauldron back to the Table.

### From quality to odds (proposal; fits both of Albert's examples)

The cauldron gives a quality *q* from 0 to 1 (time spent in the bands, weighted by phase).

- **Success** = *q*
- **Unknown** (one of the 8 neighbouring squares) = the smaller of 10% and 1 − *q*
- **Useless** = the rest

| Quality | Success | Unknown | Useless |
|---|---|---|---|
| 0.3 | 30% | 10% | 60% |
| 0.9 | 90% | 10% | 0% |
| ≥ 0.97 | **perfect:** success, and one strength level higher | | |

## 5. Open questions for Albert

1. Is the **same plant prepared two ways** allowed in one potion?
2. **The 24 regions and their 72 potions:** see the questions at the end of `REGIONS.md`.
3. **Art:** in the game, everything is printed in two inks and only magic is in colour. Should the Alchemy Table be printed like the rest of the Lab, or be one of the few magical things in full colour?
4. **Names of the six paths.**
