# The Lab: design brainstorm

*Draft for discussion, 25 October 2026. Simples in 3D (Unity, PC first). Nothing here is decided until Albert says so.*

> **Superseded in part (26 October 2026):** the potions are now witchcraft, not medicine, and the brewing rules (sections 3 to 8 here) are replaced by `BREWING.md`: a map of the four elements, plants that push the brew, and dark choices at the door. The stations, tools and controls described here still stand.

The Lab is the core of the game: plants come in, potions go out, and in between the player has to think, calculate, plan and stay organised. This document collects everything the Lab could contain, how each part works, and what should make it fun. The first Unity prototype will build a subset of it (see the last section).

## Decisions so far (from Albert)

- **3D, first person, PC first.** You walk around the house as in Iron Nest; you physically go to each place and handle things with your hands.
- **You never leave the House.** The Lab (preparation and potion-making), the Store, the Greenhouse, and your Room in the loft (a bed to sleep and pass time, and to decorate). The world outside comes in as people, letters, foragers' baskets and the view from the windows.
- **Medieval, not steampunk.** Every calculation is done the old-fashioned way: you weigh by putting weights on a balance against the plants, you count, you time by sand-glass and bells.
- **Numbers only from instruments and books.** Weights, degrees in the herbal, marks on a candle, turns of a sand-glass. Never bars or numbers floating on screen.
- **No time pressure.** Time moves only through your actions and sleep; it matters for planning slow processes and stock, never as a countdown.
- **A recipe book with swappable ingredients.** Recipes are fixed procedures, but many steps accept several plants or parts; you choose from what you have. Managing dwindling stock is part of the game.
- **Not every potion uses every tool.** A powder never sees the still; a distilled water never sees the mortar.
- **Art.** House concept 7 (the snow hut linocut): cold outside, warm home. The world is printed in two inks; only plants and potions are in full colour.

## 1. What we borrow from real practice

Real medieval and Renaissance pharmacy and alchemy give us a rich, physical vocabulary. We use it lightly, as a source of believable tools and procedures, not as a simulation.

| Real practice | What it was | What it becomes in the Lab |
|---|---|---|
| Galen's qualities and degrees | Every simple is hot or cold, dry or moist, "in the first to fourth degree" | Every plant part has two degrees, written in the herbal. They decide what a mix does |
| Al-Kindi's *De gradibus* (9th century), taken up by Arnald of Villanova (c. 1300) | A mathematical rule for the degree of a compound: the ratio of hot to cold doubles with each degree (1st = 2:1, 2nd = 4:1, 3rd = 8:1, 4th = 16:1) | **The calculation at the heart of the game**, done with counters on a counting board and a table in the book. Roger Bacon complained it was hard to use; we make it tactile |
| Apothecaries' weights | grain, scruple (20 grains), dram (3 scruples), ounce (8 drams), pound (12 ounces) | A balance and a box of brass weights. You weigh by hand |
| *Quid pro quo* lists | Lists of permitted substitutes for drugs the apothecary didn't have | The recipe book's substitution lists: the source of flexibility |
| Simples and compounds | A simple is one herb used alone; a compound is a recipe | Easy orders use one simple; harder ones are compounds |
| Forms of medicine | Powders, infusions, decoctions, distilled waters, syrups, oxymels (honey and vinegar), conserves, electuaries (powders bound with honey), pills, ointments, plasters, poultices, infused oils, tinctures | Each form is a different procedure with different stations, tools and keeping times |
| Decoctions spoil, syrups keep | Culpeper: "Syrups are made to keep, decoctions only for present use" | Every product has a keeping time, so form is a planning choice |
| Balneum Mariae, ash bath, sand bath, open fire | Ways of holding a vessel at a steady heat; water can't pass boiling | **The degrees of fire.** You set heat by choosing the bath, not by reading a thermometer (there are none) |
| Digestion, circulation in a pelican | Gentle heat for days in a sealed vessel; a vessel that keeps condensing and returning its vapour | Slow processes that run while you do other work |
| The slow furnace (*Piger Henricus*, "Lazy Henry") | A furnace with a tower of charcoal that feeds itself for days | A late upgrade for long, steady digestions |
| Distillation (alembic, cucurbit, receiver, cooling with water) | Aqua vitae by repeated distillation of wine (Taddeo Alderotti, 13th century); distilled flower waters | The still: spirit for tinctures, flower waters, essential oils |
| Fermentation | Wine, mead, vinegar | The crock makes the spirit's base and the vinegar for oxymels |
| Spagyrics (Paracelsus, 16th century) | Separate a plant into its oil, its spirit and the salt of its ash, purify each, recombine | The master process for the strongest elixirs, late in the game |
| Gathering by moon and hour (Culpeper) | Herbs are stronger gathered at the right time | Freshness, harvest time and season change potency. Mostly the Greenhouse's business, felt in the Lab |
| Timing by prayers and bells | Recipes timed "for the space of a Paternoster"; the day divided by church bells | Time is told by the village bell through the window, a sand-glass, a marked candle, and a string of beads you count |
| Old tests | The thread test for syrup, the nail test for an ointment's body, burning a spoonful of spirit, an egg floating in brine | **How you check your work without instruments** |

## 2. What makes it fun: Iron Nest's lessons, applied

1. **A chain of places, each turning the work into its next form.** An order at the door becomes a choice of recipe at the lectern, a calculation at the counting board, weighed herbs at the balance, a powder at the mortar, a brew at the hearth, a bottle on the shelf. Each step is simple; carrying a problem through all of them is the game.
2. **The tools do the arithmetic, the player does the thinking.** Counters and tables compute degrees; the player decides which herbs, how much, which form, in what order, and what to do when stock runs out.
3. **Uncertainty.** The herbal's degrees are nominal: real plants vary with season, freshness and harvest, twins hide among good plants, and some of E.W.'s lore is wrong. Tests give certainty at a cost in time and material.
4. **Commitment.** Once a herb is in the pot it can't come out. Once spirit has burnt off it is gone. You check before you act; you write your plan down.
5. **Weight and inertia.** The fire takes time to come up; a decoction takes a turn of the sand-glass; a tincture takes weeks. While one thing works, you do another. Mastery is interleaving.
6. **The house as partner and opponent.** Fires die, chimneys smoke, glass cracks if heated too fast, joints of the still leak, knives dull, vessels must be washed. Small, soft troubles with clear causes.
7. **Delayed feedback.** You see the colour in the pot at once, but the villager's note comes the next morning.
8. **Same procedures, new problems.** Every order is a different combination of need, conditions, stock and season.
9. **The player keeps the record.** The game writes nothing down for you. You write labels, notes and plans by hand.

## 3. The rules underneath

### 3.1 Qualities and degrees

Every plant part has a **heat** (hot or cold) and a **moisture** (moist or dry), each in degrees from temperate to the 4th. The herbal states them: "Moon Sage, the leaf: cold in the second degree, moist in the first."

To find what a mix will be, you use Al-Kindi's rule on each quality separately:

- Each dram of a simple hot in degree *n* counts as 2^n parts of heat against 1 part of cold (temperate counts 1 against 1). Cold simples the other way round.
- Add up all the parts of heat and all the parts of cold in the mix.
- The ratio gives the compound's degree: 1:1 temperate, 2:1 first, 4:1 second, 8:1 third, 16:1 fourth, with "beginning, middle and end" of each degree in between, as Galen's commentators divided them.

Physically: at the **counting board** you lay brass counters (jetons) in the Hot and Cold columns, a handful per dram, then compare the two heaps against the table painted on the board's edge. It is real medieval arithmetic, it is physical, and it makes substitutions meaningful: swap Moon Sage (cold 2nd) for Mother's Daisy (cold 1st) and you need more of it, or something colder alongside.

The vehicle counts too: water, honey, vinegar, wine and spirit each have qualities (honey is hot and dry, vinegar cold and dry, spirit very hot). Choosing a syrup instead of a vinegar changes the arithmetic.

This is the same two-axis plane our current brewing model already uses (`brew.gd`); the degrees are its coordinates, now computed the medieval way.

### 3.2 Virtues

Parts also carry **virtues**, the effects: soothing, sleep, binding, cleansing, warming, vigour, courage, clarity, and later magical ones. A potion works when:

- the mix sits in the degrees the recipe asks for, and
- enough of the right virtue has been drawn out of the plants, by the right method.

### 3.3 Drawing out (extraction)

Each method suits some parts and spoils others, as the real handbooks said:

| Method | Good for | Spoils |
|---|---|---|
| Infusion (hot water poured on, covered, not boiled) | leaves, flowers | roots give almost nothing |
| Decoction (boiled) | roots, bark, seeds | flowers lose their virtue; volatile scents fly off |
| Maceration (cold soaking for days) | delicate parts | slow; can sour |
| Digestion (gentle steady heat for days, sealed) | resinous and hard parts | breaks a cracked or open vessel |
| Distillation | scents and "spirits" of flowers and leaves | leaves the bitter, heavy virtues behind |
| Expression (pressing fresh juice) | succulent leaves, fruit | spoils within a day |
| Powdering | dry leaves, roots, seeds | fresh material cakes and moulds |

Fineness matters: coarse chop gives up its virtue slowly; fine powder fast, but clouds the liquid.

### 3.4 Potency, purity, harm, keeping

- **Potency** of each plant part varies around the herbal's figure: season, freshness, drying, harvest hour, the plant's own genome.
- **Purity**: soil, stalks, scum and sediment cloud a medicine. Garbling, washing, skimming, straining and settling clear it. Some orders demand a clear medicine.
- **Harm**: the poisonous twins carry harm, always active. Some processes remove some harm (boiling Widow's Lace hard, distillation leaving heavy parts behind). Spirit counts as harm for the frail.
- **Keeping**: every product has a keeping time (a decoction a day, an infusion two, a syrup a season, a tincture years, a powder a season if kept dry, an ointment months). Old stock in the Store goes off.

## 4. The recipe book

The *Antidotary* (E.W.'s, and later others you acquire) is the rigid half of the system; the plants you have are the flexible half.

A recipe page holds:

- **Name and use**, in E.W.'s voice: what it treats, for whom, what to avoid.
- **The form** (syrup, ointment...) and its keeping time.
- **Numbered steps**, each with a method, a heat, a time and quantities in apothecary weights.
- **Ingredient lines with choices.** For example: "*Of the flowers of a cold and moist herb, in the first or second degree, two drams: Moon Sage, Mother's Daisy, or Lady's Mantle.*" Some lines name one plant only; some give a rule ("any cold binding root").
- **Required degrees** of the finished medicine, so substitutions can be checked at the counting board.
- **A *Quid pro quo* page** at the back: general substitutions ("for any flower, the leaf at double weight").
- **E.W.'s marginal notes**, some wise, some wrong. Plenty of room for your own notes in the margins.

Several recipes answer the same need in different forms. A child's cough might be a syrup (keeps, sweet, mild) or an infusion (quick, weak, spoils). Which you choose depends on the person, your stock, your fuel and your vessels. The book also has gaps and old errors that you correct over time.

## 5. The forms of medicine and the stations each uses

| Form | Stations | Keeps | Notes |
|---|---|---|---|
| Simple | intake, maybe drying | varies | One herb, fresh or dried, handed over |
| Powder | drying, mortar, sieves, balance, paper packets | a season, dry | No heat at all |
| Infusion | balance, kettle, covered pot, strainer | 2 days | Quick and gentle; for leaves and flowers |
| Decoction | knife, balance, pot on the fire, strainer | 1 day | Strong; for roots and bark |
| Syrup | decoction or infusion, then honey, boiled to the thread | a season | Sweet, mild, keeps; uses lots of honey and fuel |
| Oxymel | honey and vinegar boiled, herb added | a season | Needs vinegar from the crock |
| Conserve | fresh flowers beaten with honey in a mortar | a season | No heat; uses fresh petals |
| Electuary | powders worked into warm honey on the slab | a year | Many ingredients; the classic compound |
| Pills | electuary paste rolled on the pill tile | a year | Exact doses; slow handwork |
| Distilled water | still, receivers | months | For scents and gentle virtues |
| Tincture | spirit and herbs in a jar, shaken daily, weeks | years | Needs spirit from the still; strong |
| Infused oil | oil and herbs in the sun or water bath | months | Base for ointments |
| Ointment | infused oil and wax melted in the water bath, beaten as it cools | months | The nail test checks its body |
| Plaster | ointment base with resin, spread on linen | months | For wounds and joints |
| Poultice | fresh bruised herbs with vinegar or honey, on linen | hours | Made to order, used at once |
| Elixir (spagyric) | still, crucible, filter, pelican | years | Late game: oil, spirit and salt separated and rejoined |

Most days use only a few stations. The Lab's richness is that different orders take different paths through it.

## 6. Measuring the old way

| What | Instrument | How it feels |
|---|---|---|
| Weight | Balance with nested cup weights (pound down to drams) and thin grain weights | Put the herb in one pan, add weights to the other until the beam settles level; a pointer and a little bob show balance. You choose which weights; you can weigh by difference (pan with a vessel, then add herb) |
| Small weight | A finer hand balance (later) | For grains and scruples of strong simples |
| Volume | Pint pot, gill cup, spoon, dropper (a straw or feather quill) | Fill to the mark; count drops |
| Counting and proportion | Counting board and jetons; wax tablet and stylus | Lay out counters for degrees; scratch sums on the tablet and smooth them away |
| Time, long | The village bell through the window (Prime, Terce, Sext, None, Vespers, Compline); the sun's patch moving on the floor | No clock on screen, ever |
| Time, short | Sand-glass (a half hour), marked candle, a string of beads (one bead per Paternoster) | Turn the glass, slide the beads |
| Heat | The degrees of fire: warm bed (1st), ash bath (2nd), sand bath (3rd), naked fire (4th); the pot-hook's notches over the fire | You set heat by where and how you place the vessel. You read it by bubbles: still, small pearls, fish-eyes, rolling |
| Strength of spirit | Burn a spoonful and see how much water is left | Each distillation run makes it stronger |
| Syrup thickness | The thread test: a drop between finger and thumb | Too thin spoils; too thick candies |
| Ointment body | The nail test: a drop on the thumbnail holds its shape or runs | Add wax or oil |
| Brine and vinegar strength | An egg floats or sinks | For pickling and vinegars |
| Clarity | Hold the flask up to the window or candle | Strain again, or let it settle |
| Identity | Smell a crushed leaf, taste (risky), burn a leaf in the candle, drop one in a glass of water | The twin tests from the 2D game |

## 7. The places in the Lab

Each place: what it's for, the main decision, the feel, what can go wrong, later upgrades.

**7.1 Intake bench, by the doors to the Store and Greenhouse.**
Baskets arrive: your harvest, foragers' deliveries, villagers' gifts.
- *Garbling*: sort good from bad, pull off stalks and soil, pick out the stranger that slipped into a bundle (a twin among the good ones).
- *Washing* in the basin: removes soil (purity) but wets the herb (it must dry before powdering).
- *Identification*: smell, crush, burn a leaf at the candle, drop one in the water glass.
- Decision: how much care to spend; whether this bundle can be trusted.
- Wrong: a twin goes into a medicine; mould from herbs put away wet.

**7.2 Drying.**
Strings and racks under the beams near the chimney, and slatted screens on the shelf.
- Near the fire dries fast but cooks away some virtue; in the shade it's slow and keeps it.
- You tie bundles, hang them, check them (they crackle when done).
- Wrong: too long near the fire (brittle, weak); too damp (mould).

**7.3 Knife and board.**
Chop, slice roots, bruise leaves for a poultice, strip leaves off stems.
- Decision: how fine.
- Feel: a rhythm of cuts; the pile changes.
- Wrong: a dull knife bruises instead of cutting (sharpen it on the whetstone).

**7.4 Mortars and sieves.**
A bronze mortar for dry and hard things, stone for fresh and wet, wood for gentle work.
- Grind with a circular motion. Then sieve through horsehair (coarse), linen (fine) or silk (finest). What stays on the sieve goes back to the mortar.
- Decision: fineness against time and cloudiness.
- Feel: the sound and look change as it powders.
- Wrong: grinding fresh leaves in bronze tastes of metal; powdering damp herbs cakes.

**7.5 The press.**
A wooden screw press for fresh juice.
- Turn the bar, watch the juice run into the bowl.
- The juice is strong but spoils within the day, so it has to be used or preserved (syrup, or a little spirit).

**7.6 The balance.**
At the centre of the Lab, with its box of weights.
- Herb in the left pan, weights in the right, until the beam is level. The beam swings and slowly settles; patience gives accuracy.
- Choose weights cleverly (an ounce less a dram: put the dram with the herb).
- Weigh by difference, with a dish in the pan.
- Decision: accuracy against time. Strong simples need grains, not drams.
- Wrong: a weight left in a pan, a breath of draught, a tilted beam.

**7.7 Lectern, counting board and wax tablet.**
The thinking place.
- The recipe book, the herbal and your notebook lie open here.
- You lay jetons for degrees, check the table, scratch your plan on the wax tablet, and write the recipe card you'll carry to the hearth (your handwriting, or stamps).
- Decision: which recipe, which substitutes, how much of each.
- Feel: a puzzle on the table, worked out with your hands.

**7.8 The hearth.**
The main heat: an open fire on the hearthstone, a pot crane with a hook and a toothed trammel to raise or lower the pot, a trivet, a kettle, bellows, and a basket of wood.
- Lowering the pot gives more heat and raising it less, a real medieval control.
- Bellows bring the fire up; banking it with ash holds it overnight.
- Decision: the heat for each step, and when to feed the fire.
- Feel: flames, bubbles, steam, the pot swinging slightly on its chain.
- Wrong: boil over, scorch the bottom, let the fire die mid-decoction.

**7.9 The furnace and baths.**
A brick side-furnace, burning charcoal from the Store (hotter and steadier than wood), with seats for:
- a water bath (Balneum Mariae: never above boiling, the 1st degree of fire),
- an ash bath (2nd degree),
- a sand bath (3rd degree),
- an open seat (4th degree).

You set heat by choosing the seat. That makes temperature a placement puzzle, not a number. Later: *Lazy Henry*, the slow furnace that feeds itself for days.

**7.10 The still.**
A copper or earthen alembic: a cucurbit with a head and beak, a receiver, and a Moor's head of cold water on top to cool it. You refresh the water by hand.
- Lute the joints with clay, or vapour escapes.
- Warm it slowly, or the glass cracks.
- Watch the drops and change the receiver: the first runnings are sharp, the heart is good, the tail is heavy.
- Rose waters and flower waters; aqua vitae from the crock's wine, rectified by running it again; essential oil floating on the water, skimmed with a feather.
- Decision: when to change receivers; how many runs.
- Feel: the slow drip, the smell rising.

**7.11 Slow shelf (crocks and jars).**
- The fermenting crock: honey-water to mead, wine to vinegar.
- Maceration jars: tinctures in spirit, oils in the sun on the windowsill, herb vinegars.
- Jars must be shaken daily, a small routine like Iron Nest's maintenance.
- Labels matter: in two inks all jars look alike, and only their contents show colour.

**7.12 The warm bed.**
A box of fermenting straw (or horse dung, as the alchemists used): steady gentle heat for days, at no fuel cost.
- It cools as it rots and must be renewed.
- It links to the compost from the 2D game.

**7.13 Filter stand.**
- Linen cloths, a felt cone (the "sleeve of Hippocrates") for clear liquids, settling jars, decanting.
- Patience gives clarity.

**7.14 The slab.**
A marble slab with spatulas for ointments and electuaries, a pill tile, and linen for plasters.
- Work powders into warm honey; beat an ointment as it cools; roll pills to equal size.

**7.15 Bottling desk.**
- Vials, jars, earthen pots, paper packets for powders, corks, wax and a seal.
- Write the label with a quill (in your own hand), or stamp it.
- The container affects keeping: glass and wax keep best, paper keeps powders only if dry.

**7.16 Scullery corner.**
- A water barrel, filled from snow melted by the fire in winter.
- A basin, ash-lye for scrubbing, a rack for clean vessels.
- Dirty vessels taint the next medicine, so washing is a real, short task that limits throughput.

**7.17 Out shelf.**
Finished medicines go here, labelled, to be carried to the Store or handed over at the door.

## 8. One order, start to finish (example)

A woman at the door: her little boy coughs at night and can't sleep; nothing strong, he's only small.

1. **Lectern.**
   - The book offers three answers: a syrup of Moon Sage (mild, sweet, keeps), an infusion of Mother's Daisy (quick, weak), or a Lion's Tongue electuary (strong, wrong for a child).
   - You choose the syrup. It asks for "of the flowers of a cold and moist herb, in the second degree, two drams," in honey, cold in the first degree when finished.
2. **Store.** Moon Sage flowers: you have barely a dram and a half. The book allows Mother's Daisy instead, but that is only cold in the first degree.
3. **Counting board.**
   - Daisy alone would land at the beginning of the first degree once the honey (hot) is counted. Too warm.
   - One and a half drams of Sage with one of Daisy lands in the middle of the first. Good.
   - You write it on the tablet.
4. **Intake.** The Sage flowers came from the pedlar's packet. You crush one and smell it: warm and resinous, the true plant, not its dusty twin.
5. **Balance.** One and a half drams of Sage flowers, one dram of Daisy.
6. **Hearth.** A pint of water in the small pot. Hang it high (gentle), pour on the flowers, cover, and turn the sand-glass once. Flowers must not boil, so the infusion stays below the simmer.
7. **Filter stand.** Strain through linen.
8. **Hearth again.** Add a pound of honey, lower the pot one notch, and boil gently. Test with a drop between finger and thumb until it draws a thread. The syrup turns a soft teal: soothing has woken.
9. **Bottling desk.** Pour into a stoppered flask, seal it, and write "Sage syrup, for the Hale boy, 3rd of Frostmonth" on the label.
10. **Scullery.** Rinse the pot before the next job.

While the infusion steeped, you shook the tincture jars and turned the drying bundles: interleaving.

## 9. Organisation, the real challenge

- **Limited seats of heat**: the hearth (one big pot, one kettle) and the furnace's four seats.
- **Limited vessels**: glass is precious; dirty vessels must be washed.
- **Limited bench space**: things put down take room.
- **Stock that dwindles and spoils**, especially in winter.
- **Slow processes in parallel**: digestions for days, tinctures for weeks, the crock for a month.
- **Orders that wait** (no time pressure), but take days to make, and fuel and honey run short.
- **Tools for organising**: the wax tablet for today's plan, order slips pinned on a board, labels on everything, the notebook. All of it written by the player.

A good day feels like a well-run kitchen: three things on the fire, the next powder ready, nothing burnt, every jar labelled.

## 10. The house as partner and opponent

Soft troubles with clear causes, each fixed by a small task:

| Trouble | Cause | Fix |
|---|---|---|
| The fire dies | Not fed during a long decoction | Feed it; bank it with ash at night |
| The chimney smokes | Soot builds up | Sweep it now and then |
| Glass cracks | Heated too fast, or cold water on hot glass | Warm it slowly; buy or trade for new glass |
| The still leaks | The clay lute dried and cracked | Re-lute the joints |
| The knife bruises herbs | It's dull | Whetstone |
| Taint | Dirty vessel | Wash it |
| Mould | Damp herbs stored or powdered | Dry them properly |
| Boil-over, scorching | Pot too low on the hook, unattended | Raise it, stir |
| The water barrel is empty | Winter | Melt snow in the kettle |

None of these ends the game or kills anyone. They cost time, material or a little reputation.

## 11. Progression in the Lab

- **Recipes**: new pages from letters, the pedlar, grateful villagers, old books bought in the village.
- **Tools**: start with hearth, pot, knife, one mortar, a crude balance and a few jars. Later: finer weights, sieves, glassware, the still, the furnace with baths, the pelican, the crucible, Lazy Henry.
- **Knowledge**: your notebook and margin notes. The real progression lives in what you've learned and written.
- **Harder orders** as reputation grows: compounds, conditions, rare forms.

## 12. Controls on PC (first person)

- **Moving**: WASD and the mouse. You walk between places, climb the loft ladder, open doors.
- **Hands**: left click picks up, places, or grabs a handle. Carry one thing at a time, or a tray or basket for several.
- **Handling**:
  - drag the mouse to pour (tilt), stir (circles), grind (circles), turn the press bar, pump the bellows, slide the trammel notch;
  - right click brings an object close to inspect it (read a label, smell, look through glass).
- **Writing**: draw with the mouse on labels, the tablet and the notebook (as in the 2D game), plus stamps.
- **No inventory screen and no HUD.** Everything is a physical object somewhere in the house.

## 13. Art notes for the Lab

- The house, tools, vessels and people are printed in two inks (see the colour test).
- Only plants and potions keep their full colour. So:
  - jars and flasks are ink, their contents show colour through the glass;
  - herbs on the bench are the brightest things in the room;
  - the brew's colour is the most important colour on screen and can't be confused with the room.

## 14. First prototype: the Lab only (Unity)

**Goal:** prove that preparing and brewing is fun, and that the look works, before building the rest.

**Scope:**
- The Lab as one room, walkable in first person, in the two-ink look with living colour.
- Five places:
  - intake bench (garbling and smell test);
  - balance with weights;
  - mortar and sieve;
  - lectern with the recipe book and the counting board;
  - hearth with pot crane, trammel, bellows and kettle.
- Plus bottling with a written label.
- Four plants: two good ones and their twins, one of them with flowers and a root.
- Three recipes that take different paths:
  - a powder (mortar only);
  - an infusion or syrup (hearth);
  - a decoction from a root.

  At least one has a substitution that needs the counting board.
- A door hatch where an order slip arrives and the finished bottle goes out, with a note the next morning (sleeping can be a simple bed in the corner for the prototype).
- Reuse the brewing model from the 2D game (`brew.gd`, `genome.gd`, `requests.gd`), ported to C#.

**Later prototypes add:** drying, the press, the furnace and baths, the still, the slow shelf, then the Store and the Greenhouse.

## Decided after the first read (25 October 2026)

1. **Time moves only through actions and sleep.** Each task takes its time (a turn of the sand-glass, a bell); nothing ticks while you stand still. Slow processes (drying, digestion, tinctures) advance as your actions and nights pass.
2. **Exact arithmetic first.** The counting board uses exact ratios. We test whether that is fun and soften it only if not.
3. **Tasting is allowed**, as real apothecaries did, with the twins making it risky.
4. **Timeless late medieval.** Hourglasses, nested weights, pill tiles and spagyrics are all allowed; no steampunk machinery.
5. **Colour: option A.** Indigo and amber inks on cream paper; plants and potions in full colour. The style reference is house concept 7 (the snow hut linocut), not the bland colour test.

## Decided after the Unity look test (25 October 2026)

1. **Two inks by place.** The outdoors (snow, pines, sky, anything beyond the glass) stays indigo; the house is printed in **bistre** (#36271D), a warm soot-brown like old herbal ink. Amber stays for flames only; plants and potions keep their colours. (Study: `art/ink_study/`.)
2. **Few specks.** Marks belong to surfaces and move with them. Keep the small gouge traces in the wood; white specks only now and then.
