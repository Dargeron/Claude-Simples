# Simples

**Simples is a Windows game**: first person, drawn as an ink engraving, for mouse and keyboard. Download `Simples-Setup.exe` from the [Releases page](https://github.com/Dargeron/Claude-Simples/releases/latest) and open it.

The game itself is in [`web/`](web/) (made with three.js), and [`tools/windows/`](tools/windows/) turns it into the Windows installer.

The rest of this page describes the earlier Godot game in `game/`.

## The earlier 2D game

A 2D herbalism and potion-making game for an Android tablet in landscape, made in Godot 4.7 (GDScript).

You grow plants whose shapes come from a genome, harvest and prepare them, and brew in a cauldron whose hidden state shows only as colour, steam and smell. You then answer the village's requests at the door. Lookalike twin plants mean you are never quite sure what you're holding. The game never records anything for you: your labels and notes are all you have.

- **How to build, run and test:** [CLAUDE.md](CLAUDE.md)
- **Current state, known bugs and next tasks:** [docs/STATUS.md](docs/STATUS.md)
- **Design document and full build log:** [docs/DESIGN.md](docs/DESIGN.md)
- **The original idea:** [docs/GDD_original_herbalist.md](docs/GDD_original_herbalist.md)
