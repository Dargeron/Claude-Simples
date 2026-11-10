# Making a caller's portrait

The 18 woodcut portraits in `unity/Assets/Simples/Resources/Portraits/` and the title picture were made with
these scripts on 10 November 2026 (Vertex AI through `tools/gen.py`, then reduced to the game's exact inks).
The pictures as generated are in `art/portraits/raw/`, the style references in `art/portraits/refs/`, and the
whole set on one sheet in `art/portraits/contact_sheet.jpg`.

To add a portrait for a new caller:

1. Copy this folder somewhere to work in, and make `raw/`, `final/`, `logs/` and `refs/` beside the scripts.
   Put the two references in `refs/` as PNG: `snowhut.png` (the style print) and `anchor.png` (an accepted
   portrait from the set, for example Tobin's raw picture).
2. Add the person to `PEOPLE` in `people.py`: one sentence of who they are and what they wear, and what lights
   them. Keep to the pattern: a particular, plain, worried person; medieval dress; nothing pretty.
3. `python3 gen_one.py <name> 1 set` generates `raw/<name>_t1.png`. Look at it. Reject and rerun (try 2, 3)
   if it has text, a border, grey or brown shading, anything modern, or a face without character.
   `extras.py` holds extra words for a given try.
4. `python3 post.py <name> <try>` reduces it to two colours (ink `#36271D`, paper `#F1EAD9`), crops to 3:4 and
   writes 384 x 512 to `final/` and to the game's Portraits folder. `T=` sets the threshold by hand if the
   face comes out too black or too empty.
5. The game finds a portrait by the caller's id, then by the id's first word (`agnes.png` serves
   `agnes_widow`).

`gen_title.py` and `post_title.py` made the title picture (three inks: navy, cream, amber).
