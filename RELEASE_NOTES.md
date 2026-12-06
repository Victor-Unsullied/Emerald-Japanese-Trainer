# Emerald Japanese Trainer v0.1.0-beta.1

Initial public, patch-only beta of the latest Japanese study build. This packages the existing ROM with Notes, Words, and Grammar, English species/place names, solo collection paths, island access, legendary encounters, town quests, and Secret Base guests.

## Download and apply

Download the **`.bps`** asset, or the **`.zip`** containing the patch, guides, credits, and manifest. GitHub's automatic source archives contain this distribution repository and are not playable ROMs.

Use a clean Japanese Emerald dump, **BPEJ**, **16,777,216 bytes**, SHA-1 `d7cf8f156ba9c455d164e1ea780a6bf1945465c2`. Follow the [README patching tutorial](https://github.com/Victor-Unsullied/Emerald-Japanese-Trainer#how-to-patch-your-japanese-emerald-rom) using [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/) or [Floating IPS](https://github.com/Sir-Walrus/Flips).

Expected output: **33,554,432 bytes**, SHA-1 `021d790c3a79742521e31def2f86f28aa6125c0e`, SHA-256 `265c5c862a4fb9c7a7a93a743abd75ca1cf7784eb22714c262f1344705ed1aee`.

## Controls

**R** opens help; **A** reveals English; **Start** cycles Notes / Words / Grammar; **Left/Right** selects a phrase or sentence; **Up/Down** scrolls; **L** cycles phrase details; **Select** recalls recent pages; **B/R** closes. **Select+R** forwards original R. **Select+Start** opens dictionary credits inside help.

## Verification and limits

All 43 recorded targeted suites passed for this exact build, including mGBA study/battle/Pokédex/save scenarios. Applying the release patch with Floating IPS reproduced the local output byte for byte. A full playthrough, Delta/iPhone, physical hardware, and a real 48-hour RTC wait remain untested.

The audited fixed dialogue inventories have full contextual coverage. Grammar covers 7,059/19,173 indexed sentences; 2,551 dialogue vocabulary occurrences remain unresolved. Generated Easy Chat, arbitrary player text, and general menus are not comprehensively translated. Rapid Pokédex scrolling can briefly blank help during redraw.

Back up ordinary in-game saves. Use native saves/Continue when updating; old emulator save states are not a supported migration method. RTC-dependent orders, Berries, and daily events need a stable cartridge clock.

Only patches and documentation are distributed. Supply your own base ROM. JMdict-derived dictionary data is © James William Breen / EDRDG, CC BY-SA 4.0; keep the included attribution. This project is unofficial and unaffiliated with the Pokémon rights holders.
