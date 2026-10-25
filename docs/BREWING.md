# How a potion is made

*Brainstorm and outline, 26 October 2026, built on Albert's model of the process. It extends `LAB_DESIGN.md`; where the two disagree, this file wins. Nothing here is final until Albert says so. The rules in section 2 are being tried on paper first (`docs/paper_test/`).*

## 0. In one picture

```
PLANT
  │  harvest, with shears, knife or trowel
  ▼
PARTS, in a pouch
  │  process, at the mortar, the drying strings, the still...
  ▼
INGREDIENT
  │  measure, with the balance or the ladle
  ▼
CAULDRON
  │  cook: in the right order, at the right heat; watch the colour, bubbles, thickness
  ▼
POTION  →  bottle, label, and out through the hatch
```

### The player's mental model (Albert's)

- **X part(s) of Y plant(s), put through process Z, make Ingredient A.** Sometimes one part, sometimes two or three parts from different plants.
- **A potion is made by putting the right Ingredients, in the right order, into the cauldron, and then cooking it there.** Cooking may need stirring, a certain heat, or a little of the things that always stand by the cauldron (water, honey, salt, vinegar). The cauldron shows what is happening: colour, bubbles, thickness, steam.

### What makes it a game rather than a checklist

Recipes are not the only way.

- Every plant part has known properties. They are written in the herbal, and some entries there are wrong or missing.
- An order asks for an **effect**, for example: "she needs to sleep, but nothing strong; she's only a child".
- **Any brew that has that effect works.** The book's recipes are known good answers. The player can follow one, fix one, or build their own from understanding:
  - which parts carry the right virtue;
  - how to draw that virtue out;
  - how to steer the brew so the virtue wakes.
- Orders are judged by what the potion **is**, never by whether a recipe was followed.

## 1. What every plant part carries

| Property | What it is | How the player learns it |
|---|---|---|
| **Virtues** | What it does. One to three of the eight virtues below, each with a strength from ● to ●●● | The herbal, tasting, experiments, the morning notes |
| **Temperament** | Two qualities, after Galen: **hot or cold**, and **moist or dry**, each from temperate (0) up to the 3rd degree | The herbal; taste and feel (a cold herb tastes cool and sharp, a dry one puckers the mouth) |
| **Nature** | How it gives up its virtue. **Delicate** (flowers, soft leaves): boiling destroys the virtue, so steep it off the boil or distil it. **Hard** (roots, bark, seeds): only boiling or powdering draws the virtue out. Later perhaps **oily**: only oil or spirit draws it out | The herbal; experience |
| **Harm** | Poison. The twins carry it, and a few true parts too. Harm never wakes or sleeps: it is always there | Doubt, tests, sometimes the herbal |
| **Potency** (later) | Real plants vary with the season, the hour of harvest, freshness, drying and the plant's own genome | Practice |

### The eight virtues

These are the 2D game's virtues, with the 2D game's colours (which can change).

| Virtue | Treats | Colour in the pot | Wakes when the brew is |
|---|---|---|---|
| Soothing | pain, cough, worry | sea-green | cold and moist, mildly (1st and 2nd degree) |
| Sleep | sleeplessness | lavender | cold and moist, strongly (2nd and 3rd degree) |
| Binding | wounds, bleeding, loose bowels | leaf green | cold and dry, mildly |
| Clarity | a foggy head, dull eyes | pale gold | cold and dry, strongly |
| Warming | chills, stiffness | amber | hot and moist, mildly |
| Vigour | weakness, long illness | lime | hot and moist, strongly |
| Cleansing | festering, fouled blood | white | hot and dry, mildly |
| Courage | fear, grief | flame orange | hot and dry, strongly |

## 2. Why a potion "wakes": the temperament chart

This is the heart of the system, and the part to test on paper first.

1. **The chart.** Heat runs across it (cold 3 … temperate 0 … hot 3) and moisture runs up and down (dry 3 … 0 … moist 3). Every plant part, every additive and every brew sits on one square.
2. **Each virtue has a zone.** The four corners of the chart are the four pairs of qualities (cold-moist, cold-dry, hot-moist, hot-dry).
   - In each corner, the **mild** virtue wakes close to the middle (1st and 2nd degree), and the **strong** virtue further out (2nd and 3rd degree).
   - At the 2nd degree, both are awake.
   - On the cross through the middle (where either quality is temperate), nothing wakes.
3. **A brew sits at the balance point of everything in it.** Add more of something, or something stronger, and the brew moves toward it. Precisely, it sits at the average position, weighted by amount.
   - You can almost see it on the chart: put a counter on each ingredient's square for every 10 g, and the brew sits at the middle of the counters.
4. **A virtue works only if it is both present and awake.** Present means enough of it has been drawn out of the plants. Awake means the brew sits in its zone. A virtue that is present but asleep does nothing, and shows no colour.

This is why the order matters, and why the things beside the cauldron matter: honey pulls a brew toward hot and moist, vinegar toward cold and dry, and so on. The player steers.

**About al-Kindi.** `LAB_DESIGN.md` used his rule, where each degree doubles a ratio. The balance-point rule keeps the same idea (more, and stronger, pulls harder) but can be done by eye. Al-Kindi's exact rule could come back as a master's refinement, or be dropped.

## 3. Plant parts

| Part | Notes | Usually |
|---|---|---|
| Leaf | young leaves are milder, old ones stronger; strip them from the stem, or snip them one by one | delicate |
| Flower | bud, open bloom, or petals only; strongest just as it opens | delicate |
| Stem (stalk) | carries a little of the plant's virtue; cutting it low takes everything above the cut | middling |
| Root | taproot, rhizome, tuber or bulb; digging it up usually kills the plant | hard |
| Bark | of shrubs and trees (willow); peeled in strips | hard |
| Seed | shaken from dry heads or pods; keeps for years | hard, often oily |
| Fruit, berry, hip | soft fruit spoils fast; dried, it keeps | middling |
| Sap, gum, resin | bled from a cut, scraped off once hard | oily |
| Buds | leaf buds in spring, sticky and resinous | oily |
| Pollen | shaken into a bowl; tiny amounts, strong | delicate |
| The whole herb | everything above ground, cut together | mixed |
| Cap, gills, stem (fungi) | the meadow cap and its deadly twin, from the 2D game | — |

**The first slice keeps the 2D game's four parts: leaf, flower, stem and root.**

## 4. Harvesting: tools and gestures

This is Albert's shears idea, extended to other tools. With every tool, the part you are about to take lights up (outlined in paper white) before you commit.

| Tool | Gesture | Takes |
|---|---|---|
| **Shears** | hover over a part and it lights up; click to snip; the piece drops into your pouch | single leaves, flowers, or a stem (with everything above the cut) |
| **Fingers** | pinch; drag along a stem to strip it | buds, petals, leaves by the handful, seeds shaken out |
| **Knife** | drag along a branch; slice | bark in strips, a root in rounds, scraped resin |
| **Trowel** | dig round the plant, then pull | the root. The plant is gone, unless you replant its crown |
| **Bowl or cloth** | hold under the head and shake | seeds, pollen |

- **The pouch** at your belt fills as you cut.
  - One pouch per kind keeps things clean. Tipping two kinds into one makes a mixture you can't unmix.
  - Each pouch has a tag showing what's in it and how many pieces.
- **When you harvest matters (later):** morning dew or noon, before or after flowering, the season, the plant's health.
- **Doubt:** a twin can hide in the greenhouse or in a forager's basket. You can smell it, crush it, taste it, burn a leaf, or drop one in water.

## 5. Everything you can do to a part

These are grouped by purpose. **★ marks the processes for the first Unity slice.**

### Cleaning and sorting

| Process | Tool | Gesture | Effect |
|---|---|---|---|
| Garbling (sorting) | hands, at the intake bench | pick out stalks, soil, insects, the stranger in the bundle | purity; catches twins |
| Washing | basin of water | swish | removes soil, but wets the herb, which must dry again before powdering |
| Stripping | fingers | drag along the stem | leaves off the stem |

### Cutting and grinding

| Process | Tool | Gesture | Effect |
|---|---|---|---|
| ★ Chopping | knife and board | a rhythm of cuts, coarse to fine | finer gives up its virtue faster, but clouds the brew |
| Bruising | pestle, pressed lightly | press | releases juice and scent (for poultices and quick infusions) |
| ★ Grinding to powder | mortar and pestle | circles | needs a dry part; a powder gives up its virtue at any heat, even a hard root; clouds a little |
| Sieving | sieves of horsehair, linen, silk | shake | sorts fine from coarse; what stays behind goes back to the mortar |
| Grating, rasping | grater | rub | hard roots and bark |
| Pressing for juice | screw press | turn the bar | fresh juice at full strength, and moister; spoils within a day |

### Drying and heat

| Process | Tool | Gesture | Effect |
|---|---|---|---|
| ★ Drying | strings and racks near the chimney | hang a bundle; it crackles when done | one degree drier; keeps its virtues; weighs about a quarter as much; keeps far longer; takes a day or two |
| Fire-drying | rack right over the fire | — | fast, but delicate virtues weaken |
| ★ Roasting | pan on the fire | shake the pan | one degree hotter and one drier; delicate virtues die; harm falls a little |
| Charring to ash | crucible | — | late game: the "salt" of a plant (spagyrics) |

### Drawing out in a liquid (these make liquid Ingredients)

| Process | How | Effect |
|---|---|---|
| Infusion | hot water poured on, covered, not boiled; a turn of the sand-glass | draws delicate virtues; roots give little; keeps two days |
| Decoction | boiled in water | draws hard virtues; destroys delicate ones; keeps a day |
| Cold maceration | soaked in water, wine or vinegar for days, shaken daily | gentle; can sour |
| Tincture | soaked in spirit for weeks, shaken daily | draws nearly everything, even oily virtues; a little hotter and drier; keeps for years |
| Infused oil | herbs in oil, warmed in the sun or a water bath | the base for salves (later) |
| Syrup, oxymel | boiled with honey (and vinegar) to the thread; tested between finger and thumb | sweet; keeps a season |
| ★ Distillation | the still: light it, watch the drops, change the receiver | a flower or leaf water. It keeps only delicate virtues, leaves all harm behind in the pot, and is one degree moister. Also gives an essential oil to skim off |
| Fermenting | the crock | wine, mead, vinegar; spirit, by distilling wine |
| Digestion | a sealed vessel in gentle heat for days | slowly draws hard and resinous virtues |

### Separating and clearing

| Process | How | Effect |
|---|---|---|
| Straining | linen cloth and funnel | removes bits (clarity) |
| Settling and decanting | let it stand, pour off the top | clarity, at no loss |
| Skimming | skimmer | takes scum off a boiling pot |
| Clarifying with egg white | stir a beaten white into a hot syrup, then skim | an old trick: the scum takes the cloudiness with it |
| Reducing | boil it down | thicker, stronger, drier |

## 6. Measuring and moving things

- **Weight: the balance and its brass weights.** Herb in one pan, weights in the other, until the beam settles. Numbers are allowed now, so the weights can be stamped in plain grams (see the questions).
- **Liquid:** a ladle (one measure), cups with marks, a spoon, a quill for drops.
- **Vessels:** pouch, bowl, mortar, jar, vial, flask, bottle, crock.
  - A funnel and a strainer cloth move liquids cleanly.
  - A vial or jar holds one Ingredient, and anything can carry a label.
- **Transfers are real actions:**
  - tip the pouch into the mortar;
  - scrape the powder into a bowl;
  - pour the infusion through a cloth into a flask;
  - ladle the potion through a funnel into a vial.

## 7. The cauldron: the cooking game

### What you control

| Factor | How | You read it by |
|---|---|---|
| **Heat** | feed the fire, work the bellows, hang the pot higher or lower on the toothed trammel | the bubbles: still, small pearls (off the boil), simmer, rolling boil; steam; sound |
| **On or off the boil** | raise the pot, or let the fire sink | as above. Hard parts give their virtue only on the boil; delicate parts only off it |
| **Order and timing** | what goes in when | the colour that appears. Book recipes say things like "until it turns green" |
| **Time** | a turn of the sand-glass; time passes only through actions | the sand-glass; how deep the colour has grown |
| **Stirring** | circles with the ladle; speed and direction (sunwise or widdershins, as in the 2D game) | swirl and foam. Stirring speeds the drawing-out and keeps the bottom from scorching |
| **Liquid** | add water, or boil it down | the level inside the pot; thickness |
| **Thickness** | boil down; honey; starchy roots | how the ladle drips; the thread test |
| **The additives, always at hand** | water, honey, salt, vinegar (later wine and spirit) | each pulls the brew toward its own corner of the chart |
| **Clarity** | skim the scum; strain at the end | cloudiness, scum on top |

### The additives

| Additive | Temperament | Also |
|---|---|---|
| Water (snow-melt) | cold 1, moist 2 | thins; cools a little |
| Honey | hot 1, moist 2 | sweetens, so children will take it; preserves |
| Vinegar | cold 1, dry 2 | sharpens; preserves |
| Salt | hot 1, dry 2 | dries; preserves |
| Wine, spirit (later) | hot and dry | draws out oily virtues; spirit counts as harm for the frail |

### What can go wrong (softly)

- The pot boils over.
- It scorches (too little liquid, not stirred).
- A delicate virtue boils away.
- A twin's harm gets in.
- The potion is cloudy.
- The brew overshoots its zone, so the strong virtue wakes when you wanted the mild one.
- Too much water: enough virtue went in, but the potion is too thin (later).

### Cues

- **What the brew shows:** colour (one per awake virtue, mixed), clarity, scum, bubbles, steam, thickness, scent wisps and sound.
- **Instruments:** with numbers allowed, they can arrive as upgrades. A thermometer; marks on the pot; a "temperament glass" (the 2D game had a temperament dial, slightly miscalibrated on purpose).

## 8. Recipes, orders, and building your own

### A book recipe (Albert's format)

> **A sleeping draught for a child** (from E.W.'s book)
>
> *Ingredient 1:* 20 g of Moon Sage leaves, chopped.<br>
> *Ingredient 2:* 10 g of Mother's Daisy flowers, dried.
>
> 1. Bring a pot of water to the boil, then raise it until it only pearls.
> 2. Add Ingredient 1 and stir sunwise until the water turns sea-green.
> 3. Add a spoon of honey.
> 4. Add Ingredient 2. If lavender shows, it is too strong for a child: add a spoon of vinegar.
> 5. Strain and bottle. Keeps three days.
>
> (Why it works, by section 2, counting 10 g or one spoon as one counter: the leaves and the dried daisy sit at cold 1, moist 1, where Soothing wakes. Honey pulls toward hot and moist, but three cold counters outweigh one spoon, and the brew stays at cold 1, moist 1. Fresh daisy is moist 2: it would tip the brew to moist 2, where Sleep wakes too. That is why the recipe dries it first, and keeps vinegar at hand: it pulls toward dry without warming. Salt would not do: it is warm as well as dry, and would push the brew onto the temperate line, where nothing wakes at all.)

### An order (what the village asks)

> *Hale's wife, at the door:* "My little girl coughs all night. Something gentle, and sweet if you can: she won't take bitter."

What it needs: Soothing, awake and strong enough; nothing strong awake; no harm; honey welcome.

### Building your own: the planning loop

1. **Read the need:** which virtue or virtues, how much, and what is forbidden.
2. **Find parts that carry it,** in the herbal and your own notes.
3. **Choose how to draw it out:** delicate parts off the boil or distilled; hard parts on the boil or powdered.
4. **Plan where the brew will sit on the chart,** and correct it with amounts or additives.
5. **Check your stock,** and substitute where you must.
6. **Cook, watch the cues, and correct.**

A recipe is only a plan that somebody wrote down.

## 9. Knowledge, numbers and writing

*Rule changed on 26 October 2026.*

- **Numbers** may appear in the game: weights, measures, instruments.
- **Writing** appears in the world: books, labels, notes, tags. There is still no floating HUD.
- **Still open:** does the game also record what you discover (auto-labels, a journal), or do you note it yourself? See the questions.

## 10. The first Unity slice, concretely

- **Plants:** Moon Sage, Mother's Daisy, Knitbone, and one twin (Pale Lace).
- **Parts:** leaf, flower, stem, root.
- **Tools:**
  - shears, trowel and pouch;
  - knife and board, mortar, drying strings;
  - the hearth, with pot, trammel and fire;
  - balance and weights, ladle, funnel, vials and labels;
  - the lectern, with the herbal and the temperament board.
- **Processes:** chop, dry, powder, roast, distil. The still can wait until late in the slice.
- **Additives:** water, honey, salt, vinegar.
- **Orders:** three to five, like the paper test's.

## 11. Open questions for Albert

1. **Units.** Plain grams and millilitres, or the old apothecary units (grains, drams, ounces) for their flavour?
2. **Discoveries.** Does the game record what you discover (for example, a herbal page that fills in once you have tested a plant), or do you note it yourself (margins, stamps)?
3. **Harvest in the Lab.** For the slice, are potted plants on the bench and a basket from the Greenhouse door enough?
4. **Waking.** Is "both present and awake" clear and fun, or should the zones be simpler, for example one virtue per corner?
