# Credits and licensing

## Game and development foundation

Pokémon Emerald and associated characters, graphics, sound, names, and other original material belong to their respective rights holders, including Nintendo, Game Freak, Creatures, and The Pokémon Company. This unofficial fan project claims no affiliation or endorsement.

The local development work uses [PRET's Japanese Emerald disassembly](https://github.com/pret/pokeemerald-jp) at upstream revision `6806c3e`. That development tree, original game source/disassembly, ROMs, and extracted assets are not part of this distribution repository. Screenshots illustrate the modified game and are not a separately licensed game-asset library.

Original local additions include study annotations and interface integration, solo progression, encounter/quest integration, and player guides. Website and packaging code in this repository were prepared for this distribution. No blanket open-source license is asserted over the binary patch or underlying game.

Box artwork titled **Emerald Fluent Frontier Version** was supplied by the project owner and is reproduced unchanged in the README and release bundle. Pokémon characters and marks remain the property of their respective rights holders.

## JMdict dictionary attribution

Dictionary data derives from **JMdict English**, © **James William Breen and the Electronic Dictionary Research and Development Group (EDRDG)**, distributed under **Creative Commons Attribution–ShareAlike 4.0**. Adaptations filter readings, shorten/combine glosses, expose ambiguity, and add conservative lexical inflection and romanization notes. These are dictionary candidates, separate from contextual sentence translations.

- [JMdict project](https://www.edrdg.org/wiki/JMdict-EDICT_Dictionary_Project.html)
- [EDRDG licence statement](https://www.edrdg.org/edrdg/licence.html)
- [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)
- [Legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode)
- [Adaptation notice](licenses/JMDICT.md)

The in-game acknowledgement is available with **Select+Start** inside study help. Retain these credits with redistributed dictionary extracts and patches containing them. EDRDG does not endorse this project.

## Tools and release references

- [mGBA](https://mgba.io/): targeted emulator verification.
- [Floating IPS](https://github.com/Sir-Walrus/Flips), v198: BPS generation and independent round-trip verification. Not bundled.
- [Rom Patcher JS](https://github.com/marcrobledo/RomPatcher.js): alternative patching tool; not bundled. The website's small BPS decoder is original repository code implementing the [BPS format](https://github.com/Sir-Walrus/Flips/blob/master/bps_spec.md).
- [Project: Pi release](https://github.com/jinxshinx/Project-Pi/releases/tag/1.3.4): reference for patch-only release packaging, base-ROM instructions, credits, and linked GitHub Pages documentation.
- [Emerald Rogue](https://github.com/Pokabbie/pokeemerald-rogue): reference for feature/FAQ presentation. Its game source is not included here.
- [GitHub Pages publishing documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site): hosting setup.

References informed presentation and distribution conventions; their game code, patches, and web assets were not copied into this repository.
