# Direction: what Simples is

*Decided 9 to 10 November 2026 by Claude (Fable), whom Albert gave full leadership for a night. Everything here is Albert's to overrule; the list for him to confirm is at the end. Earlier decisions it rests on are in `ALCHEMY.md`, `REGIONS.md`, `MINIGAMES.md` and `LAB_DESIGN.md`. This file wins where they differ.*

## The game in one paragraph

You are the valley's new herbalist, alone in a crooked house in deep winter. By night people knock at your door, ashamed to come by day. Each names a trouble, never a potion. You cut what the plants will give, work it at the stations, plan a brew on the brass Alchemy Table, cook it in the cauldron, and hand one bottle through the hatch, or shut the door. At dawn a note under the door tells you what your answer did. The valley starts small: a cow, a brute, a dying soldier. By the fifth night your bottles decide who is burned, who rules, and how many of forty live.

## The four pillars

1. **A bottle is an answer to a story.** Every caller has several good answers and no right one. Every other bottle still does something. The player's skill is reading people and knowing their own shelf.
2. **Alchemy is geometry you do by hand.** Albert's Table: three Ingredients, their middle, one square. Planning a brew is a small puzzle; making it is ten seconds of handwork at each station and a minute at the cauldron.
3. **Everything is scarce, and nothing is timed.** Two cuttings a plant a night; a candle that burns only when you work. The clock never runs while you think.
4. **Knowledge is the progression.** The Table marks what you have made; the book is half true; incense costs silver. When the torches come, the house burns with its marks, and what you carry into the next life is in your head.

## The night

| | |
|---|---|
| **Dusk** | The plants have grown back (2 cuttings each; 3 on the first night). The candle is whole (14 notches). The game saves. |
| **Night** | Callers knock as the candle burns: the first at once, the next after 3 notches, the third after 6. Each waits at the door until dawn for one bottle. |
| **The candle** | Burns one notch for each try at a station and each brew. Talking, cutting plants, reading and planning on the Table are free. At the candle you can also watch a notch burn (to bring the next knock), or snuff it. |
| **Dawn** | Snuffing the candle ends the night. Each caller's ending is read out; silver, goodwill and reputation change; unanswered callers count as a shut door. |
| **The tithe** | 5 silver at the dawn after night 3. Missing it costs goodwill. |
| **The torches** | At goodwill 0 the lane comes with torches. The player may wake at the last dusk and choose again, or begin again. |
| **The thaw** | After night 5, an epilogue built from what happened. The chapter ends. |

The numbers live in one place, `Rules` in `unity/Assets/Simples/Scripts/Night/Game.cs`.

Why these:
- **A full brew costs four notches** (three stations and the cauldron), so a night holds about three brews: enough to answer everyone only if nothing fails and nothing is spent on finding new potions. Hard minigames (one cutting, two Ingredients) are how a good player buys slack.
- **Knocks follow the candle,** so new demands arrive while the pantry is already half spent. That's the "you can't help everyone" of the original idea, without a timer.
- **Tokens, cuttings and bottles carry over** from night to night. Stocking the shelf on a quiet night is good play.

## The craft, after Iron Nest (0.6)

*Added 10 November 2026 by Claude for 0.6, "The Craft", when Albert asked for a night on brewing and growing "inspired by Iron Nest".*

- **Read the apparatus, not a bar.** Nothing in the craft draws a gauge on the screen. The crucible's glow, the size of the bubbles and the steam, the colour of the drops, the paste losing its chopped bits, the white flowers on the aludel's lid, the brew that shines when its heat is right, the point on the brass mirror, the sand in the glass. Words on screen say *how* to play a station; the apparatus says *how it is going*.
- **Work it with its own parts.** The cauldron's bellows are pumped by holding them; its three brass tokens are dropped in from a tray on the rim; the setting is steered by the bellows, a water jug, a whisk and the salt. The mortar keeps time with a pendulum.
- **Every action answers.** A sound, a movement, a puff, a clink: a struck brass token jumps out of a station that succeeds, smoke rises from one that fails, a good brew is ladled into a bottle and corked.
- **The house needs you.** The garden (below) needs water every night, and gives back what it is given.

## The garden

The bench under the west window holds ten pots: E.W.'s six plants and four empty pots. The numbers are in `Rules`; the rules in `Alchemy/Garden.cs`.

| | |
|---|---|
| **Vigour** | A plant bears as many cuttings a night as its vigour (1 to 5; E.W.'s plants start at 3). You count them on the plant: berries, flowers, roots. |
| **Water** | Each plant likes its soil dry (Mandrake, Yarrow, Henbane, Rue), moist (Belladonna, Vervain, Mugwort, Hellebore) or wet (Fern, Wolfsbane). The soil's print shows its wetness (pale to black); a thirsty plant hangs its leaves, a drowning one yellows. The can is filled at the bucket and poured by holding E (or a finger) on a pot. The soil dries between nights. |
| **Dawn** | Kept to its liking: +1 vigour. Parched or drowned: -1. Cut bare: -1. The dawn page has a line "On the bench". With `WetFar` 0.45, a dry-loving plant can never be parched (it bears drought; it drowns) and a wet-loving one can never drown (it parches in two dry days); the moist ones suffer either way. E.W.'s book says so. |
| **Greenfly** | A plant that suffered (parched, drowned or cut bare) may catch greenfly at dawn, and they cross to its neighbours. While it has them it cannot grow, and two colonies or more weaken it; they multiply each dawn. Hold E (or a finger) on the plant to pick a colony off; nothing can be cut until it is clean. |
| **Seed** | At full vigour, kept well, a plant sets one seed in its saucer. Picked up, it can be sown in any empty pot; the pedlar's seed works the same way. A sown seed in damp soil comes up at the next dawn and bears at the one after (vigour 2). |

Why: the cuttings are the night's scarcest thing, and now they are something you grow, not a fixed ration. Cutting a plant bare gets more tonight and less tomorrow; watering is a small ritual each night, quick, tactile, and easy to get wrong.

## The first lesson

On a new game's first night (once per machine: `PlayerPrefs "lesson_seen"`), E.W.'s paper tags hang one at a time on what to do next, and a card in the corner says what and why: hear the knock; cut Wolfsbane, Vervain and Yarrow; ferment them; lay the tokens on the Table; brew; give the bottle; water two pots; snuff the candle. It teaches the whole loop with the first caller's own trouble and the book's first rhyme. The pause page puts it away or begins it again. The book's first spread is "The craft, in short" and "Of the bench".

## The three stakes

- **Silver** is shown as a number (a purse). Callers pay by what the bottle did for them. Dark work pays; kindness mostly doesn't. Silver buys incense, seed and instruments from the pedlar, and pays the tithe.
- **Goodwill** is never shown as a number. The dawn page ends with how the lane treats you ("They nod to you at the well"). It starts at 5; talk of witchcraft and deaths laid at your door wear it down; at 0, the torches.
- **Reputation** is never shown as a number either. It rises by one when the whole valley will tell the story, for good or ill. In chapter one it only colours the dawn page; later it should gate who dares knock (see `ROADMAP.md`).

## Finding potions

- **The Table's plate is engraved with the 24 branches, not the potions.** A potion's square is found by brewing on it, and then it is enamelled.
- **E.W.'s book** (the lectern) gives three recipes outright, hides three in rhymes, and says roughly where each minor potion lies. Three of its squares are one step wrong, on purpose.
- **Proofs.** Every Ingredient once made leaves a tin proof in the Table's drawer. Proofs can be laid on the map and measured like tokens, for nothing. This is what makes planning a game: try a triple, see where it lands, then decide what to grow and make.
- **Incense** (2 silver a cone from the pedlar) is burned on a square. If a potion lies in that square or the eight round it, the smoke gathers there (a scribed ring). If not, a dot of ash marks nine empty squares. No two potions are neighbours.
- **A point on a line belongs to the lower square** (toward Water and Earth). One brew in twenty lands exactly on a line; without this rule float rounding would decide. See `tools/alchemy/exact.py`.

## The story so far (chapter one, five nights)

- **The house** was Ellen Wray's (E.W.). She taught the player and has gone to a hut in Harrow Wood, where the children call her Mother Hulda. On night 3 Brother Anselm asks for courage to burn "the hag". On night 5 either Ellen comes to say goodbye, or Anselm comes back with a list.
- **Threads:** the miller's cow and the cowherd (night 1 to 4); Agnes and Jory (2 to 4); the manor's marriage, Maud, Lady Isolde (3 to 4); the bailiff's child, and the sweating sickness in the low farms (5).
- **How it's written** is in `WRITING_CALLERS.md`. The files are `unity/Assets/Simples/Data/Callers/callers_*.json`; `tools/check_callers.py` checks them.

## Look and sound

- **The look stays:** bistre ink indoors, navy outdoors, amber only for flame, colour only for living things and magic. Tone settings changed for the big room: exposure 2.0, paper above 0.45 (lit walls are calm paper, shadows solid, hatching only between).
- **Outside the door** the lane falls to the village in its hollow: gables under snow, the church, pines. Callers are cloaked figures built in code.
- **Every panel** is cream paper with a thin rule, set in IM Fell English (1670s; OFL). `Ui.cs` is the only place styles are made.
- **Sound** is the Godot game's synthesised set (`tools/sfx*.py`), copied to `Resources/Audio`. The brew's simmer follows its heat. Music is one quiet pad, with a harp over the pages between nights.

## What is deliberately left out of 0.5

- The other rooms (Store, Greenhouse, loft). The whole game is one room and a door.
- Stronger potions (two or three of each Ingredient), doubled Ingredients, the rim.
- Identifying plants, twins, writing your own labels and notes (the Godot game's best idea; see `ROADMAP.md`).
- Using your own potions as tools (Truth at the hatch, Night Vision for yourself).

## For Albert to confirm or overrule

1. **The game is played at night, at the door,** not by day at a shop counter. The Store can still come later as a second place to be asked things.
2. **Scarcity numbers:** 2 cuttings, 14 notches, knocks at 0 / 3 / 6.
3. **Goodwill and reputation are hidden** behind the lane's mood line.
4. **Proofs** make planning free once an Ingredient is known. This softens "the game never records knowledge": the Table records what you *made*, never what it did or who lied.
5. **Incense** as the silver sink that buys knowledge, with ash marks for misses.
6. **A click sets a token on its square.** Dragging still works; clicking saves the fiddling.
7. **The pedlar** sells four more plants as seed (Henbane, Mugwort, Rue, Hellebore) and, on night 4, a trigon that finds a brew's point in one move.
8. **The darkest endings** (a child given Poison, the pot-boy, the forty) are written plainly and briefly. You said the game may go fully dark; say if any should go.
9. **The story's spine:** Ellen Wray is Mother Hulda.
10. **The question at the hatch ("give Tobin this bottle?") waits half a second** before it can be answered, because it comes up under the pointer and a bottle can't be taken back.
11. **Chapter two's spine** is proposed in `CHAPTER_TWO.md`: the bishop's Official holds a court in the valley over Lent, and its witnesses come to your hatch. Five questions for you are at its end.
12. **The garden's numbers** (0.6): vigour 1 to 5, start 3; +1 at dawn when kept to its liking, -1 when parched, drowned or cut bare; seed at full vigour; likings dry/moist/wet as listed under "The garden". A first guess, never played by a person.
13. **No gauges on the screen** for the stations and the cauldron (0.6): everything is read from the apparatus. If a station is too hard to read this way, the fix is a clearer sign on the apparatus, not a bar.
14. **The cauldron's heat is shown by the brew shining** when it is right, steaming and spitting when too hot, lying dull when too cool. It replaces the heat bar.
15. **The first lesson runs once per machine**, on a new game's first night, and can be begun again from the pause page.
16. **A water bucket by the bench's east end** fills the can. The baked watering can under the bench, the room's crude furnace stones, brazier, crock stand and cloth bellows were removed from the room model; the modelled apparatus replaces them.
17. **Care pays about double** (0.6): `tools/garden_sim.py` (five nights, many runs) finds a careful gardener takes about twice the cuttings of a careless one, and that cutting every plant bare every night (90) loses to leaving one part on each (117). I kept that, rather than a smaller reward, because the garden is the mechanic you asked to focus on; the candle still caps what a night can use. One forgotten night only makes a plant thirsty (`WetFar` 0.45); two in a row parch it. A careful player needs 6 to 13 seconds of pouring a night.
18. **Greenfly** (0.6): a consequence of neglect, not a random tax: only a plant that suffered catches them (half the time), and they spread to a neighbour a third of the time. Picking them off is a short hold on the plant. A careful gardener should rarely see them.

