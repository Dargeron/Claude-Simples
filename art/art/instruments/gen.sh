#!/bin/bash
cd /home/claude/simples/art/instruments
G=../../tools/gen.py
STYLE="Gouache storybook illustration with soft painterly brushwork and warm light from the upper left, matching a cosy herbalist's cottage. Isolated object centred on a plain pure white background, no shadow on the background, no text, no numbers, no frame."
python3 $G hydrometer.png 9:16 2K "An old glass hydrometer standing perfectly upright: a long thin clear glass stem on top, a fat clear glass bulb below it, and a small round bulb of lead shot at the very bottom. Inside the stem a strip of plain cream paper with three faint coloured bands and fine lines, but no numbers or letters. Seen straight from the front. $STYLE" > hydrometer.log 2>&1 &
python3 $G thermometer.png 9:16 2K "An old brass-framed glass thermometer standing perfectly upright, for dipping in a cooking pot: a long narrow brass plate with a glass tube on it, a round glass bulb at the bottom, a small brass hook at the top. The tube is empty and clear, with fine engraved lines on the brass beside it but no numbers or letters. Seen straight from the front. $STYLE" > thermometer.log 2>&1 &
wait
touch done
