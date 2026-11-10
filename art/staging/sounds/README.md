# Staging sounds (sfx14)

Made by `python3 tools/sfx14.py art/staging/sounds` (synthesis only, shares `tools/sfx.py`; fixed random seed, so rerunning gives the same files). Not yet in the game: copy what is wanted to `unity/Assets/Simples/Resources/Audio`.

Levels are measured on the decoded Ogg (mono mix, full scale 1.0). Like the existing set, every file is normalised to 0.85 peak before encoding, so the decoded peak can read slightly over 1.0 (Vorbis overshoot; existing clunk, thunk and cork do the same). RMS is what differs. Existing comparable sounds: clunk -17.3 dB, thunk -16.3, cork -16.7, uncork -17.3, drip -15.1, plop -18.9, knock_door -19.1, pour_loop -15.6, grind_loop -17.4, rustle1 -23.3, chime -15.0, creak -13.4, whoosh -15.6.

The volume column is a suggested `Sfx.Play` volume (1.0 = the same as the existing set at its normal level), chosen so the RMS lands near its existing neighbours.

| file | length | peak | RMS | what it is | suggested volume |
|---|---|---|---|---|---|
| bellows_in.ogg | 0.90 s | 1.03 | -14.1 dB | Bellows opened: softer, lower intake with faint leather. | 0.6 |
| bellows_out.ogg | 0.75 s | 1.04 | -15.6 dB | Bellows squeezed: puff of air, leather creak, nozzle hiss. | 0.8 |
| board_creak_1.ogg | 0.50 s | 1.06 | -15.5 dB | Floorboard creak under weight, low, slow, groaning downward. | 0.6 |
| board_creak_2.ogg | 0.38 s | 1.06 | -13.0 dB | Floorboard creak, shorter and rising in pitch. | 0.6 |
| bottle_fill.ogg | 1.20 s | 1.10 | -8.8 dB | Liquid into a small glass bottle; air-column pitch rises (about 350 to 600+ Hz). | 0.4 (loud, sustained: -8.8 dB RMS) |
| can_set.ogg | 0.80 s | 1.08 | -18.1 dB | Metal watering can set down: thud plus tinny ring (higher and thinner than clunk). | 0.7 |
| cork_in.ogg | 0.50 s | 1.11 | -15.2 dB | Cork pushed into a bottle: squeak, then hollow thud. | 0.9 |
| drip_2.ogg | 0.72 s | 0.98 | -19.8 dB | Drop into a glass flask, with a small echo drop; variation on drip.ogg. | 0.9 |
| fail_thud_soft.ogg | 0.80 s | 1.08 | -15.1 dB | Damp low thud with a short fizz. | 0.8 |
| ladle_dip.ogg | 0.90 s | 1.10 | -15.1 dB | Ladle dipped into thick brew: slide, gloopy blooping. | 0.9 |
| leaf_rustle.ogg | 0.46 s | 0.88 | -20.7 dB | Brushing past potted-plant leaves. | 1.2 |
| pendulum_tick.ogg | 0.14 s | 1.12 | -17.3 dB | Tiny wooden tick. | 0.8 |
| pendulum_tock.ogg | 0.14 s | 1.16 | -16.5 dB | Tock, about a quarter lower than the tick. | 0.8 |
| pestle_grind_loop.ogg | 1.50 s | 0.93 | -16.5 dB | LOOP. Stone pestle in mortar, three strokes, gritty. Crossfaded seam. | 0.9 |
| pot_set.ogg | 0.50 s | 1.08 | -18.5 dB | Clay pot set down on wood: dull knock with a clay ring. | 0.7 |
| seed_rattle.ogg | 0.90 s | 0.98 | -24.0 dB | Seeds shaken three times in a paper twist. | 1.0 |
| sizzle.ogg | 0.50 s | 0.82 | -25.3 dB | Sparks / hot metal hiss, brief. | 1.2 |
| soil_pat.ogg | 0.40 s | 1.10 | -15.4 dB | Two soft pats of fingers on soil. | 0.8 |
| stamp.ogg | 1.20 s | 1.10 | -17.4 dB | Brass token struck in a press: clunk with inharmonic metal ring. | 0.7 |
| step_wood_1.ogg | 0.34 s | 1.20 | -12.4 dB | Footstep, soft leather shoe on old boards: heel thump, hollow board resonance, toe settling. Four variants (pitch, weight, timing differ). | 0.5 |
| step_wood_2.ogg | 0.34 s | 1.20 | -12.0 dB | Footstep, soft leather shoe on old boards: heel thump, hollow board resonance, toe settling. Four variants (pitch, weight, timing differ). | 0.5 |
| step_wood_3.ogg | 0.34 s | 1.12 | -14.6 dB | Footstep, soft leather shoe on old boards: heel thump, hollow board resonance, toe settling. Four variants (pitch, weight, timing differ). | 0.5 |
| step_wood_4.ogg | 0.34 s | 1.12 | -11.8 dB | Footstep, soft leather shoe on old boards: heel thump, hollow board resonance, toe settling. Four variants (pitch, weight, timing differ). | 0.5 |
| success_chime_soft.ogg | 1.60 s | 0.96 | -14.6 dB | Wooden knock then struck glass, a fifth apart (G5 to D6), light reverb. | 0.7 |
| water_fill.ogg | 1.30 s | 0.94 | -17.7 dB | Can dipped in a water butt: splash, glugs rising in pitch, slosh. | 0.8 |
| water_pour_loop.ogg | 2.00 s | 0.96 | -13.4 dB | LOOP. Water from a can rose onto soil: noisy stream, bubbles, soft patter. Crossfaded seam. | 0.7 |

## Notes
- Loops (`water_pour_loop`, `pestle_grind_loop`) are built as the other loops are: 0.25 s tail crossfaded into the head. Seam step is within ordinary sample-to-sample noise, no click. Neither has a pitched component to phase-clash.
- Stereo: slight Haas widening, as in the rest of the set.
- Weakest: `bottle_fill` (the rise is modest, bubbly rather than clearly a scale), `sizzle` (quiet, almost all above 5 kHz, thin on small speakers), `seed_rattle` and `leaf_rustle` (quiet and high, like rustle1; raise volume if lost under the room tone), and the creaks (stick-slip is synthetic; unheard).
- Nothing here has been listened to.
