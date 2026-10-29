# The minigames: six paths and the cauldron

*Decided on the night of 29 October 2026 by Claude, at Albert's request, from the three ideas per path in `ALCHEMY.md` (section 3) and the cauldron options (section 4). Albert's to overrule. Being built into the Unity prototype.*

## What all six paths share

- **One station each** in the Lab. Walk up and use it, as with the Table, and the view settles on the apparatus.
- **Choose a Component** from what you've harvested, then **a difficulty**:

| | Components in | Ingredients out | Margins |
|---|---|---|---|
| Easy | 2 | 1 | wide and slow |
| Medium | 1 | 1 | |
| Hard | 1 | 2 | narrow and fast |

- **About ten seconds** of play, with a mouse or one finger. Keys work too.
- **Success:** the Ingredient's token, stamped with its square, goes to the Table's tray.
- **Failure:** the Components are spent and nothing comes out. The game says plainly what went wrong ("too early: it isn't done"), so the player learns.
- **Each path tests a different skill.** A player bad at one kind can lean on paths that use another:

| Path | Minigame | Skill |
|---|---|---|
| Calcination | White heat | timing |
| Fermentation | Burp the crock | rhythm |
| Distillation | Catch the heart | reading a change |
| Trituration | Steady circles | gesture |
| Decoction | The simmer | steady control |
| Sublimation | Hot below, cold above | two things at once |

## The six

### Calcination: White heat (crucible in the coals)
- The crucible glows dull red, then cherry, orange, yellow, white.
- **Click or tap once** to pull it out with the tongs while it's white.
  - Too early: it isn't done.
  - Too late: it cracks.
- The colours don't come at a steady pace: the coals breathe, so a stage can linger or rush.
- **White lasts:** Easy 1.2 s, Medium 0.7 s, Hard 0.4 s.

### Fermentation: Burp the crock (crock by the hearth)
- Pressure builds in waves: the lid rattles harder and the bubbles climb.
- **Lift the lid (click) at each peak,** three times. Lifting early wastes a wave; lifting late lets the lid blow.
- **Waves to hit:** Easy 2 of 3, Medium 3 of 3, Hard 3 of 3 with shorter peaks.
- A blown lid ends a Hard run at once.

### Distillation: Catch the heart (the alembic)
- Drops fall from the spout. First they run **cloudy** (the head), then **clear** (the heart), then **yellow and oily** (the tail).
- **Swap the receiving flask in** (click) when the clear drops start, and **out** (click) before the tail.
- The heart lasts 3 s on Easy and 1.8 s on Hard.
- **Purity** is the clear drops caught, minus the cloudy and oily ones that got in. It must reach 60%, 70% or 80%.

### Trituration: Steady circles (mortar and pestle)
- **Grind by circling** the mouse or a finger around the mortar.
  - Too fast spills.
  - Too slow and the paste cakes.
- While the speed is in its band, the paste grows glossy and a ring of progress fills. Out of the band, it slowly drains.
- **Fill it within ten seconds.** The band is wide on Easy and narrow on Hard.

### Decoction: The simmer (pot on the trammel)
- **Drag the trammel** up or down to lift the pot from the fire or lower it.
- The bubbles must stay at "fish-eyes", between "pearls" and "rolling", while the fire flares and fades on its own.
- **Time in the band fills the brew.** A boil-over (rolling for more than a second) costs time, and ends a Hard run.

### Sublimation: Hot below, cold above (the aludel)
- **Two controls at once:**
  - the **bellows** heat the bottom: hold the left side of the screen, or the left button;
  - the **wet cloth** cools the lid: hold the right side, or the right button.
- Both drift on their own. **Keep both in their bands** to fill the brew.
- On a tablet that's two thumbs; with a mouse, both buttons; with keys, A and L.

## The cauldron

The cauldron makes the potion from three Ingredients. This is option E ("three phases") from `ALCHEMY.md`, made simpler for the first prototype.

1. **Raising.** Pump the bellows until the bubbles reach the potion's heat. Fire potions want a fierce boil, Water potions barely a shiver; it follows the branch's place on the Table.
2. **Adding.** Put the three Ingredients in, one at a time, each while the brew is in its heat band (the band glows). An Ingredient dropped out of band lowers the quality.
3. **Setting.** A small brass mirror over the cauldron shows the brew's point near its square, as on the Table, and the point drifts.
   - Four hearth actions push it back:
     - **bellows** toward Fire;
     - **water** toward Water;
     - **whisking** toward Air;
     - **salt** toward Earth.
   - Hold the point in its square for the last few seconds.
   - The drift's direction and strength come from the branch: the outer branches drift harder.

**Quality** (0 to 1) is the share of time spent in band across the three phases, weighted toward the Setting. The outcome follows `ALCHEMY.md`:
- **Success** with chance *q*;
- **the unknown** (a neighbouring square) with chance min(10%, 1 − *q*);
- **useless** otherwise.
- **Perfect** (*q* ≥ 0.97) makes the potion one strength higher.

In the prototype, a brew landing on an empty square, or on the empty centre, is useless whatever the quality. That's the useless-brew note from the instant version.

## Later, not in the first prototype

- Quantities: two or three of each Ingredient for medium and strong potions, with tighter margins.
- Each potion's own twist on the cauldron routine. For now it comes from its branch alone.
- The other two ideas per path, as variants or upgrades of the stations.
