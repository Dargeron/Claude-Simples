#!/bin/bash
cd /home/claude/simples/art
G=../tools/gen.py
python3 $G bg_shop.png 16:9 2K "A gouache painting of the front room of the same herbalist's cottage as the reference image, in exactly the same soft gouache storybook style, palette and light. Straight-on front elevation at eye level, perfectly level horizontal lines, like a theatre stage set. On the left half: a sturdy arched wooden front door, closed, with iron hinges and a latch, set in a whitewashed stone wall, a small doormat in front of it, and plenty of empty floor in front of the door where a visitor could stand. On the right half: a long wooden shop counter at the same height as the worktable in the reference, its top clear and empty, a small brass bell on the left end of the counter, shelves of jars and bundles of dried herbs on the wall behind the counter, and a small dark slate hanging on the wall. Flagstone floor. Warm late-afternoon light. No people, no animals, no text, no letters, no signature, no frame." ref_hearth.png > bg_shop.log 2>&1
for who in "an old woman wrapped in a shawl, leaning on a walking stick" "a stout miller with a flour sack over one shoulder and a cap" "a small girl holding a rope that leads a little goat" "a tall young soldier in a long coat holding his helmet under his arm" "a thin fisherman in an oilskin hat carrying a basket"; do
  n=$(echo "$who" | awk '{print $2"_"$3}' | tr -d ',')
  python3 $G visitor_$n.png 3:4 1K "A solid flat black ink silhouette of $who, full body, standing, facing slightly to the right, like a Lotte Reiniger paper cut-out, crisp clean edges, no inner details, no face, the whole figure filled with one flat black. Plain pure white background, no ground, no shadow, no text." > visitor_$n.log 2>&1
done
touch shop.done
