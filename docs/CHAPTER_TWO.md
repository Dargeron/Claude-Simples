# Chapter two, proposed: "The Lenten Court" (nights 6 to 10)

*Proposed 10 November 2026 by Claude (Fable), at the end of the night that made chapter one. Nothing here is built and nothing is decided: Albert chooses the spine (`ROADMAP.md`, task C3). It is written so that, once he says yes or changes it, a writer can start on the callers the same day. The questions for him are at the end.*

## Why a court

Chapter one ends with the thaw, and it leaves five big things open, each as flags the game already keeps:

| What chapter one leaves | Flags | What it wants next |
|---|---|---|
| A friar's list of names, perhaps with yours on it | `simpler_named`, `two_named`, `witches_confessed`, `hunt_ended`, `hunt_put_off`, `anselm_*` | Somebody with the power to act on a list |
| Who rules the valley's conscience | `prior_rules`, `prior_exposed`, `prior_dead`, `prior_fell` | A reckoning over Harrow Wood's timber |
| The low farms | `farms_saved`, `farms_burned`, `farms_spared_sick`, `farm_folk_homeless`, `valley_plague` | Hunger, blame, and too few hands for the ploughing |
| Ellen Wray | `ellen_gone`, `ellen_stayed`, `ellen_dead`, `hulda_burned`, `ellen_taught`, `house_given` | Her name, her book and her hazel stick as evidence |
| People you made or broke | `wat_healed`, `tobin_maimed`, `widow_made`, `bet_knows`, `isolde_free`, `agnes_named_you`, `bailiff_owes`, `manor_scandal` | Witnesses |

One event pays all five off: **when the roads open, the bishop sends an Official to hold a court in the valley over Lent.** If your name is on the list, the court is about you. If the hunt was ended, it is about the prior and his timber, and you are the witness everybody wants. Either way the valley's people come to your hatch at night, because each of them must stand up and say something in the morning.

## The idea in play

**You never go to the court. The court comes to your door, one frightened person at a time.** A hedge-witch is not asked to speak, only spoken about. For five nights the callers are witnesses, and each names a trouble as before: *I must say what I saw and I can't stop shaking. I saw nothing and they want me to have seen it. I want to forget what I know before they ask.* Every bottle is still an answer to a story. Now it is also a line of testimony.

- Boldness makes a witness say it louder: for you or against you, whichever they believed.
- Forgetting removes a witness, and the Official notices who has forgotten.
- Truth makes them say what they really saw, which the dawn page will show you never fully knew.
- Sleep keeps them from the hearing. So does a shut door, differently.

The player's skill is the same as in chapter one (read the person, know the shelf), with one new turn: **remember what you did to these people.** Bet comes knowing or not knowing who made her a widow. Old Wat, healed, will say anything for you, and his saying it is the worst evidence of all.

## The five nights

| Night | Its name | What happens |
|---|---|---|
| 6 | The roads open | Mud. A stranger asks for something small and harmless and pays too well: the Official's clerk, come ahead to see what the house sells. Two callers from the open threads (the farms; the mill). |
| 7 | Ash Wednesday | The lady, or her steward, comes about the court (`isolde_*`, `manor_*`): she can speak to the Official, at a price. The bailiff, about spring's tithe and who is left to pay it. The pedlar, with news from the town and a new instrument. |
| 8 | The Official lodges | The court sits tomorrow. Three witnesses, chosen by flags from those you touched in chapter one. Anselm, if he lives (`anselm_broken`, `anselm_confessed`, `anselm_young`...), or the clerk who holds his list. |
| 9 | The night before | The Official himself, hooded, alone. He has a trouble too; everybody does. Ellen, or what is left of her (her stick, brought as payment by somebody who shouldn't have it). One witness nobody expected. |
| 10 | The hearing | It is heard through the hatch. Callers come from the court as it sits: one to warn, one to gloat, one to ask a last thing that can still change the finding. At dawn, the verdict. |

After night 10, a second epilogue: **Easter.** Who was hanged, who rules, whether the house still has a simpler in it.

## What must be built (small, in this order)

1. **Callers that need a reputation** (`ROADMAP.md`, C2). Strangers come only if the valley tells stories of you: `"reputation": 2` on a caller. Size S to M.
2. **A tally in flags.** Witnesses' endings set `witness_for_1` ... or `witness_against_1` ... (plain flags; the game has no counters and needs none). `Night.Sleep` on night 10 counts them. Size S.
3. **A second way to lose** (C5): the verdict. If it goes against you and the lane will not stand for you (goodwill low), the last page is the rope, not the torches, with the same two buttons. Size S.
4. **The verdict page.** The dawn page of night 10 reads the finding first, then the notes. Size S: it is the dawn page with a heading.
5. **Optional, and only if Albert wants it in this chapter:** the doubling instrument and the great branches (B4), sold by the pedlar on night 7. A few witnesses then ask for things only a great potion does. Size L. The chapter works without it.

`Rules.LastNight` becomes 10. The first epilogue (the thaw) stays, as the page between the chapters.

## How to write it (for the writers)

- **Four files, one writer each**, to the pattern in `WRITING_CALLERS.md`:
  - `callers_court.json`: the clerk, the Official, Anselm or his successor, the callers of night 10.
  - `callers_witnesses.json`: the witnesses of nights 8 and 9. Each `requires` a chapter-one flag, so each player meets the people they marked. Write eight; any player sees four.
  - `callers_spring.json`: the farms, the mill, Hob at the lambing, the weaver's house (`agnes_*`, `alys_*`, `jory_*`).
  - `callers_manor2.json`: Isolde or her steward, the bailiff (old, hardened, softened, or new), the charcoal burner and the prior's timber.
- **About fifteen callers, three a night**, each answering every minor potion, a useless brew and a shut door, as now. That is about 230 endings.
- **Every caller gets a line under Truth** (`callers_truths.json`). In this chapter the Truth lines matter more: they are what the witness will say if made to.
- **Every night must work for a player who did nothing notable in chapter one:** each `requires` caller needs a plain neighbour without one, so no night is short. `tools/story_sim.py` finds short nights; raise its night count to 10.
- **Done when:** `tools/check_callers.py` says "all good"; `tools/story_sim.py` says "NO HOLES"; random play loses (torches or rope) in 40 to 55% of runs and careful play in under 15%; and `nightdemo` plays to the Easter page.

## One thread to plant for chapter three

A child comes to learn. If Alys lives (`alys_grown`, `alys_taken_in`), it is Alys; if not, one of the farm children. She asks for nothing you can brew. She asks what the plants are called. The answer sets one flag, and chapter three is about what you taught, as chapter one was about what Ellen taught you.

## For Albert

1. **Is the court the right spine?** The other candidates were a famine spring (the farms and the tithe) and a rival healer from the town. Both fit inside the court as side threads; neither pays off the friar's list.
2. **May a verdict end the game,** as the torches do? It gives the hidden goodwill a second meaning: whether the lane stands between you and the rope.
3. **Do you still never leave the house, even for your own trial?** The proposal says yes, and makes it the point of the chapter.
4. **Great potions in this chapter, or later?** They would give the Table something new to find while the story turns. They are also the largest piece of work.
5. **The child who comes to learn:** plant her now?
