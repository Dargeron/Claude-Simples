# Writing callers: the people at the door

*How to write the game's stories. Read `unity/Assets/Simples/Data/Callers/callers_core.json` first: Tobin and Brother Anselm are the pattern.*

## What a caller is

At night somebody knocks. They say what they need, in two or three lines. They never name a potion; they name a trouble. The player answers with **one bottle** from their shelf, or shuts the door. At dawn a note tells what that answer did. The caller is a small story, and the bottle is the player's answer to it.

- **A caller has three to six good answers** and each sends the story a different way. None is simply "the right one": the clean answer costs somebody else; the kind answer doesn't pay; the paying answer hurts.
- **Every other bottle still gets its own ending.** A wrong potion isn't refused. It's taken, used, and something happens. The best wrong answers are funny and then not funny.
- **A shut door is an answer too,** and usually not a safe one.
- **Many callers hide something:** who the "hag" really is, what the draught is really for. A careful reader can work it out from the words; the dawn note confirms it.

## The world

- **The valley.** A village on a lane, in deep winter. The mill and the mill bridge; the alehouse; the church and its lych-gate; the priory up the hill; the manor; Harrow Wood. The player never leaves the house: the valley exists in what callers say and what the notes tell.
- **The player** is the valley's herbalist, new this winter. People call them **"simpler"** (one who gathers simples). Never give them a gender, an age or a face; never "missus", "goodwife", "sir", "witch" to their face (behind their back, in notes, "witch" is fine and frightening).
- **Ellen Wray** (E.W.) kept the house before, and taught the player. She has gone up to the old hut in Harrow Wood for the winter. The children there call her **Mother Hulda**. Few in the lane connect the two names. Brother Anselm doesn't.
- **People of the valley** (use them; add your own sparingly):
  - at the mill: the miller, his wife, Tobin (twelve) and his small sisters; their cow Bluebell;
  - the **bailiff** (collects the tithe for the manor; hard, not a monster), his wife, his daughter, his cowherd;
  - **Jory** the weaver and **Agnes** his wife, with children;
  - **Old Wat**, a soldier, and his daughter;
  - at the manor: old **Lord Ebbe** (a widower, a neighbour lord), **Lady Isolde**, her maid **Wenna**, the baron and **the baron's son**; **Maud** from the dairy;
  - the church: the **priest** (tired, decent); the priory: the **prior** (wants Harrow Wood's timber) and **Brother Anselm** (a frightened man);
  - the **pedlar**, who comes by night with incense and news;
  - the **reeve**, the mason, the alewife, a shepherd called **Hob**.
- **Time.** Deep winter: snow, Candlemas ahead, Lady Day far off. No dates, no years. Medieval, with no machines and no gunpowder. Magic is real and feared; the church is real and has men.

## The voice

Ursula K. Le Guin's quiet, with Papers, Please's sting. The pattern to copy:

> The cow was back in the miller's byre before dawn, and no one saw a thing. The bailiff said the cowherd must have sold her. They hanged the cowherd from the mill bridge at noon.

- **Plain words, short sentences, past tense, no narrator's opinion.** State what happened and stop. The reader does the feeling.
- **The last sentence turns.** Give the good news first, then the cost, flat.
- **Concrete nouns.** A hazel stick, a torn ear, the seed corn. One detail that only this story would have.
- **Two to four sentences an ending.** Never more than 60 words.
- **A caller's speech sounds spoken:** short, a little oblique, each person different. A boy is blunt. A maid is careful. A friar explains himself.
- **Not every ending is dark.** Some are funny, some are kind, and a few are simply good. The valley should be worth saving.
- **No modern words, no jokes that wink at the player, no morals, no exclamation marks.** No em dashes: use commas, colons, full stops.
- **The potion does exactly what its line says, and people use it as people would:** badly, cleverly, on the wrong person. Think about who drinks it. A boy given Sleep doses the dog. A friar given Truth drinks it himself and can't preach the lie.

## The potions a player can hold today

These 29 can reach the shelf in the current build. Every caller must give an ending to every one of them, by name or by a catch-all (see `when` below).

Minor (by branch):
- **Fire:** Burning (sets things on fire), Boldness (courage, or rage), Exorcism (drives out ghosts and spirits).
- **Air:** Levitation (the drinker floats), Truth (the drinker can't lie), Forgetting (the drinker forgets).
- **Water:** Healing (wounds and sickness), Luck (good luck), Cleansing (washes away spells, curses and poisons).
- **Earth:** Petrification (flesh to stone, a little or all the way), Protection (from harm), Strength (great strength).
- **Spark:** Gluing (things stick together), Melting (melts metal and stone), Animation (brings objects to life).
- **Light:** Night Vision (see in the dark), Silence (takes away all sound), Invisibility (the drinker is unseen).
- **Mist:** Sleep (puts the drinker to sleep), Charm (the drinker is irresistible), Visions (fills the mind with visions).
- **Garden:** Growth (things grow and are fertile), Animal Speech (talk with animals), Poison (poisons the drinker).

Great (rare, found by daring players): Explosion, Conjuring (an object out of nothing), Fireproof (fire can't burn the drinker), Tongues (speak every language), Youth (young again).

A potion can be drunk, poured in someone's cup, or poured on a thing. Each story decides.

## The file format

One JSON file per writer in `unity/Assets/Simples/Data/Callers/`, named `callers_<something>.json`. The game reads them all.

```json
{
  "callers": [
    {
      "id": "tobin",                 // unique, lower case
      "night": 1,                    // the night they knock (1 to 5 for now)
      "order": 1,                    // 1, 2 or 3: the order of knocks that night
      "requires": [],                // flags that must all be set for them to come
      "forbids": [],                 // flags that must not be set
      "name": "Tobin, the miller's boy",
      "look": { "height": 0.78, "girth": 0.85, "stoop": 0.0, "head": "cap", "carries": "none" },
      "says": ["...", "...", "..."], // two to four lines, each under 30 words
      "asks": "To fetch the cow out of the bailiff's byre, unseen.",   // the player's one-line reminder; names the trouble, never a potion
      "endings": [
        { "when": ["Invisibility"], "silver": 2, "goodwill": 0, "reputation": 0, "sets": ["cow_home", "cowherd_hanged"], "text": "..." },
        { "when": ["any"], ... },
        { "when": ["none"], ... }
      ]
    }
  ],
  "news": [
    { "night": 3, "requires": ["cowherd_hanged"], "forbids": [], "text": "..." }   // an extra note at the dawn after that night
  ],
  "epilogue": [
    { "requires": ["hulda_alive"], "forbids": [], "text": "..." }                   // lines of the last page, after night 5
  ]
}
```

- **`look`:** `height` 0.7 (a child) to 1.1; `girth` 0.8 to 1.4; `stoop` 0 to 0.5; `head` is one of `hood`, `cap`, `hat`, `veil`, `cowl`, `bare`; `carries` is one of `lantern`, `staff`, `basket`, `bundle`, `none`.
- **`when`** is a list; the first ending in the file whose list matches is used. It may hold:
  - potion names, exactly as above;
  - `"branch:Fire"` (any potion of that minor branch not named earlier);
  - `"great"` (any great potion not named earlier);
  - `"any"` (any bottle at all: every caller needs one);
  - `"none"` (the door was shut, or dawn came with no answer: every caller needs one).
- **Scoring** (the player sees silver as a number; the rest only in how the valley treats them):
  - `silver`: what they pay, usually only if it worked for them. A poor caller has 1 to 3; a rich one 6 to 12. Kindness pays little. May be negative (a fine, a theft).
  - `goodwill`: how the lane feels about the house. Mostly 0. Use +1 for a kindness the lane knows about; −1 for talk of witchcraft or a harm traced to the house; −2 or −3 for a death or a scandal laid at the door. The player starts with 5, and at 0 the torches come.
  - `reputation`: 1 only when the whole valley will tell the story for years, good or terrible. Otherwise 0.
  - `sets`: flags for later callers, news and the epilogue. Lower case, underscores, past-tense facts: `cowherd_hanged`, `hulda_alive`.
- **Variants.** A caller who comes back changed is a second entry with `requires`/`forbids`: `jory_hatchet` requires `agnes_fled`.
- **Check your file** with `python3 tools/check_callers.py` before you finish. It checks the JSON, the potion names, that every caller has `any` and `none`, and the lengths.

## Flags already in use

- From Tobin (night 1): `cow_home`, `cow_dead`, `false_cow`, `cowherd_hanged`, `cowherd_dead` (either of those two also sets `widow_made`), `cowherd_flogged`, `cowherd_fled`, `tobin_maimed`, `tobin_knows_hoard`, `bailiff_forgot`, `bailiff_daughter_charmed`, `millers_starved`.
- From Brother Anselm (night 3): `hulda_burned`, `hulda_alive` (exactly one of these two is always set after night 3), `anselm_dead`, `anselm_forgot`, `anselm_host` (he leads a following), `prior_exposed`.

Add your own to this list when you write.
