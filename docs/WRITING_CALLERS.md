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
- From the bailiff (night 5, `callers_end.json`): `bailiff_child_lived`, `bailiff_child_died`, `bailiff_child_stone` (exactly one of these three), `bailiff_child_young` (she is four again), `bailiff_dead`, `bailiff_owes` (he owes the house a debt), `bailiff_softened` (the tithe cart passes the poorest doors), `bailiff_hardened`, `bailiff_wife_forgot`, `tithe_barn_burned`.
- From Ellen Wray (night 5, comes only if `hulda_alive`): `ellen_gone`, `ellen_stayed`, `ellen_dead` (exactly one of these three), `ellen_taught` (she gave a square of the Table), `ellen_cleared` (she passed the ordeal), `ellen_young`, `ellen_flew`, `ellen_forgot`, `ellen_surpassed`, `house_given`.
- From Brother Anselm's return (night 5, comes only if `hulda_burned`): `hunt_ended`, `hunt_put_off`, `simpler_named` (the player's name is on his list), `simpler_church_friend` (the lane takes the house for his helper), `witches_confessed`, `two_named`, `anselm_confessed`, `anselm_broken`, `anselm_gone`, `anselm_young`; he may also set `anselm_dead`, `anselm_forgot`, `anselm_host`, `prior_exposed`.
- From the priest (night 5, the low farms): `farms_saved`, `farms_burned`, `farms_spared_sick`, `valley_plague` (exactly one of these four), `holy_well`, `swine_drowned`, `thorn_hedge`, `farm_folk_homeless`, `lane_defied`, `priest_saint`, `priest_gone`, `prior_fell`, `prior_dead`, `prior_rules` (the prior holds the valley), `baron_dead`, `baron_mad`, `baron_forgot`.
- From Wenna (night 3, `callers_manor.json`): `maud_dead`, `isolde_wed_son` (Isolde has the baron's son; Maud lives), `isolde_wed_ebbe` (still promised to Lord Ebbe), `manor_scandal` (exactly one of these four is always set after night 3), `son_forgot` (the baron's son lost his whole memory), `son_wed_maud` (he was disowned and married Maud), `isolde_dead`, `isolde_child` (she is eight again).
- From Nessa (night 3): `nessa_heard` (she learned what the cat says), `giant_cat`, `nessa_dead`, `nessa_burned_out`.
- From the baron's son (night 4, id `maud_ghost`, comes only if `maud_dead`): `maud_laid` (her ghost rests), `son_knows` (he knows whose bottle it was), `son_forgot_maud`, `betrothal_broken`, `son_dead`.
- From Lady Isolde, promised to the son (night 4, id `isolde_bride`, comes only if `isolde_wed_son`): `isolde_fled`, `isolde_dead`.
- From Lady Isolde, promised to Lord Ebbe (night 4, id `isolde_ebbe`, comes only if `isolde_wed_ebbe`): `isolde_free` (no wedding to Lord Ebbe), `ebbe_dead`, `ebbe_young`, `ebbe_forgot`, `isolde_nun`, `isolde_fled`.
- From the manor's steward (night 4, comes only if `manor_scandal`): `manor_forgot`, `steward_exposed` (he is locked up for the tithe), `manor_tribute` (the manor expects free bottles), `servants_rose`, `potboy_dead`.
- From Bet, the cowherd's widow (night 4, comes only if `widow_made`): `bet_provided` (her children are fed or housed), `bet_gone` (she left the valley), `bet_knows` (she knows what the miller's boy carried).
- From the charcoal-burner (night 4, comes only if not `widow_made`): `burner_brother_lived`, `burner_brother_dead`.

- From Hob (night 1, `callers_lane.json`): `hob_ewe_saved`, `hob_ewe_dead`.
- From Agnes (night 2): `jory_dead`, `agnes_fled`, `agnes_dead`, `agnes_stays` (exactly one of these four is always set after night 2), `jory_poisoned`, `jory_forgot`, `jory_stone`.
- From Old Wat (night 2): `wat_dead_easy`, `wat_dead_hard`, `wat_healed`, `wat_stone`, `wat_young`.
- From Jory with his hatchet (night 4, comes only if `agnes_fled`): `agnes_found`, `door_broken`, `jory_gone`, `jory_maimed`, and Agnes's `jory_*` flags.
- From Agnes, widowed (night 4, comes only if `jory_dead`): `agnes_cleared`, `agnes_gone`, `agnes_hanged`, `agnes_named_you`, `agnes_wed_col`, `col_dead`, `col_forgot`, `col_gone`, `col_maimed`, `jory_walks`.
- From Alys, the weaver's eldest (night 4, id `agnes_child`, comes only if `agnes_dead`): `alys_grown`, `alys_taken_in`, `jory_child`, `jory_hanged`, `jory_sober`.
- From Agnes again (night 4, comes only if `agnes_stays`): `agnes_gone`, `agnes_stone`, `alys_dead`.
- The game itself sets `tithe_paid` or `tithe_missed` at the dawn after night 3.

Add your own flags to this list when you write.

## Truth at the hatch

A bottle of Truth on the shelf can be poured for a caller before answering them. They then say what they were keeping back: one or two lines, in `callers_truths.json`, by caller id. Write one for every caller. It should change how the player reads the request (who else pays, what they really want, what they are afraid of) without naming the best bottle.
