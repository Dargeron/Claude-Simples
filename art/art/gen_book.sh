#!/bin/bash
cd /home/claude/simples/art
while [ ! -f tools.done ]; do sleep 5; done
python3 ../tools/gen.py book2.png 4:3 2K "An old leather-bound book lying open and flat, seen from directly above, two large blank cream paper pages with soft aged edges and a gentle fold in the middle, worn brown leather cover visible around the edges. No bookmark, no ribbon, no writing, no drawings. Gouache storybook illustration with soft painterly brushwork and warm light. Isolated on a plain pure white background, no text, no frame." > book2.log 2>&1
touch book.done
