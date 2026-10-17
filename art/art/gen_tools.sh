#!/bin/bash
cd /home/claude/simples/art
G=../tools/gen.py
STYLE="Gouache storybook illustration with soft painterly brushwork and warm light from the upper left, matching a cosy herbalist's cottage. Isolated object centred on a plain pure white background, no shadow on the background, no text, no frame."
python3 $G mortar2.png 1:1 2K "A heavy round grey stone mortar bowl, empty, seen from the front and a little above so the whole inner rim is visible as an ellipse. The entire inside of the bowl is filled with one flat solid pure magenta colour (#FF00FF), perfectly uniform, no shading inside. No pestle. $STYLE" > mortar2.log 2>&1
python3 $G pestle.png 1:1 1K "A single grey stone pestle, a short rounded club shape, lying diagonally with the thick grinding end at the lower left and the handle at the upper right. $STYLE" > pestle.log 2>&1
python3 $G board.png 4:3 2K "A worn old wooden chopping board, rectangular with a rounded handle on the right end, seen from the front and above at a gentle angle so its flat top surface is clearly visible, empty, knife marks on the wood. $STYLE" > board.log 2>&1
python3 $G knife.png 4:3 1K "An old kitchen knife with a dark wooden handle and a slightly curved steel blade, lying horizontally, blade on the left and handle on the right, edge facing down. $STYLE" > knife.log 2>&1
python3 $G rack.png 21:9 2K "A long wooden drying rack: one straight round wooden pole with seven small wooden pegs sticking down from it, hanging from two short ropes at its ends, nothing hanging on it. Front view, perfectly horizontal. $STYLE" > rack.log 2>&1
touch tools.done
