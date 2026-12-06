# Emerald Japanese Trainer

<p align="center">
  <img src="docs/assets/box-art.jpg" alt="Fan-made Emerald Fluent Frontier Version box art showing Rayquaza studying Japanese" width="640">
</p>

<p align="center"><strong>Emerald Fluent Frontier Version</strong><br>Fan-made box art for a Japanese-learning adventure in Hoenn.</p>

Learn Japanese while exploring Hoenn. This fan-made enhancement keeps the Japanese game text and adds contextual English help, vocabulary, grammar, and a solo path to all 386 species.

**[Website and browser patcher](https://victor-unsullied.github.io/Emerald-Japanese-Trainer/)** · **[Download v0.1.0-beta.1](https://github.com/Victor-Unsullied/Emerald-Japanese-Trainer/releases/tag/v0.1.0-beta.1)** · **[All features](FEATURES.md)**

This repository distributes a **BPS patch**, player documentation, screenshots, and website/packaging tools. Supply your own clean Japanese Pokémon Emerald dump. Base ROMs, patched ROMs, the Pokémon disassembly, and extracted game assets are excluded. The development checkout remains separate.

## Start playing

1. Use an unmodified **Japanese Emerald**, game code **BPEJ**, **16,777,216 bytes**.
2. Check its SHA-1: `d7cf8f156ba9c455d164e1ea780a6bf1945465c2`.
3. Open the [browser patcher](https://victor-unsullied.github.io/Emerald-Japanese-Trainer/#play). Your file is processed locally in your browser. Alternatively, download the `.bps` from the release and apply it with [Floating IPS](https://github.com/Sir-Walrus/Flips) or [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/).
4. Open the resulting 32 MiB `.gba` in your emulator. Enable a working cartridge clock for timed features.
5. Press **R** for study help. **A** reveals English, **Start** changes tabs, and **B** returns to the game.

The English/USA ROM and previously patched ROMs are incompatible. Extract your own dump from its archive first. Keep checksum validation enabled.

## What is included

| Feature | What you get |
| --- | --- |
| Japanese study overlay | Notes, Words, and Grammar for dialogue, Birch's introduction, phone calls, owned Pokédex entries, catch registration, and supported offline battle contexts |
| Reviewed language coverage | All 12,950 contexts in the audited fixed dialogue inventories; 386 Pokédex entries, 26 move references, and 68 battle contexts |
| English names | Species names plus supported town, route, landmark, and major character names; custom nicknames are preserved |
| Solo collection | A checked acquisition graph for 386/386 species, 108 postgame wild roots, all nine starters, and 12 trade-evolution alternatives |
| Events and legends | Four locally granted island tickets and nine added visible legendary/mythical encounters |
| Japanese-version activities | Trainer Hill course selector, two original four-floor courses, and all nine Altering Cave configurations |
| More Hoenn to explore | Two town mysteries, specialty counters, 48-hour Master Ball orders, town follow-ups, repeat BP lessons, and five Secret Base guests |

## Player guides

- [Study controls and exact coverage](guides/STUDY.md)
- [Solo completion and all 386 acquisition paths](guides/SOLO.md)
- [Trade evolutions, tickets, Trainer Hill, and Altering Cave](guides/OFFLINE.md)
- [Legendary encounters](guides/LEGENDARIES.md)
- [Town mysteries, shops, and rewards](guides/TOWNS.md)
- [Secret Base guests](guides/GUESTS.md)
- [Restored Ruby/Sapphire encounter locations](guides/ENCOUNTERS.md)

## Release status

**v0.1.0-beta.1** packages the existing local build `021d790c3a79742521e31def2f86f28aa6125c0e`; it introduces no gameplay changes. All 43 recorded targeted suites passed for that exact image. The patch was applied back to the clean base with Floating IPS and the output matched byte for byte. See [verification](VERIFICATION.md) and the [release manifest](release.json).

This is an initial public beta. A full playthrough, physical hardware, Delta on iPhone, and an actual 48-hour RTC wait have not been verified. Grammar covers 7,059 of 19,173 indexed sentences; 2,551 dialogue vocabulary occurrences remain unavailable. Generated Easy Chat, arbitrary player text, and general menus lack comprehensive sentence translations.

Back up ordinary in-game saves before updating. Native save layout is retained and targeted save/Continue checks passed. Old emulator save states are not a supported migration method; an older save may need a step or map re-entry to spawn added actors. Preserve finite gifts and one-off captures to complete the collection.

## Credits and distribution

Based on the local Japanese Emerald work using [PRET's pokeemerald-jp](https://github.com/pret/pokeemerald-jp), upstream revision `6806c3e`. Thanks to the PRET community, mGBA, Floating IPS, and Rom Patcher JS. Dictionary extracts derive from **JMdict**, © James William Breen and the **Electronic Dictionary Research and Development Group**, under **CC BY-SA 4.0**. [Credits and licensing](CREDITS.md).

This is an unofficial fan project, unaffiliated with Nintendo, Game Freak, Creatures, or The Pokémon Company. Their game content and marks remain theirs. Share the patch and these guides; do not upload base or patched ROMs to this repository. [Contributing](CONTRIBUTING.md).
