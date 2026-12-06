# Feature inventory

This inventory describes the exact build in [release.json](release.json). The public release contains a BPS patch and player resources; development sources and game images stay outside this repository.

## Learn from the Japanese on screen

- **R** pauses supported local gameplay and opens contextual help. **B/R** returns without advancing dialogue or choosing a battle action. **Select+R** forwards the original R input.
- **Notes** reveals an English translation with A and explains selected phrases. L cycles notes, spelling/readings, rōmaji, already-seen examples, and applicable Gen III move effects.
- **Words** provides sentence-level vocabulary, readings, names, and particles. A `~` explicitly marks a dictionary suggestion. Unresolved words say so.
- **Grammar** explains constructions and conjugations in context. Start cycles the three tabs; Left/Right changes sentence; Up/Down scrolls.
- Contexts include fixed script/trainer dialogue, Birch's opening, phone/TV/Frontier/service text, added quests, owned Pokédex information and fresh catch registration, and supported offline battle messages/commands/selected moves.
- Select recalls up to eight recent pages. History is session-only and clears on native heap resets, including battle entry and title/reload. Select+Start opens dictionary credits.
- All **12,950** distinct contexts in the audited fixed dialogue inventories are annotated. The compiled total is **16,478 exact contexts**, including 13,574 individually authored contexts, 235 rule expansions, and 2,669 additional deduplicated finite Frontier bindings. These categories are not separate counts of reviewed conversations.
- Full English references cover **386 Pokédex entries**, **26 moves**, and **68 battle contexts**. There are 16,851 selected phrase notes and 6,983 dictionary forms.
- Grammar covers **7,059/19,173** indexed sentence blocks. Vocabulary has 9,131 contextually reviewed cards across 5,710 exact pages, with **2,551 unavailable dialogue occurrences**. Dictionary suggestions and grammar coverage are not complete translations of every possible screen.
- Partial typing gives fragment vocabulary; ambiguous or unrecognized text does not receive a guessed translation. Generated Easy Chat, arbitrary imported/player text and general menu labels lack comprehensive coverage. Live link battles do not pause for local help.

## Recognizable names, Japanese dialogue

All 386 species have English display names, including existing default Japanese nicknames. Custom nicknames remain intact. Supported displays use English names for Hoenn's 16 cities/towns, Routes 101–134, selected landmarks, and major characters. Some constrained or ambiguous name fields retain Japanese. Dialogue and moves remain Japanese, with their original spellings available in study help.

## Complete the collection solo

- Restore the seven normal Ruby/Sapphire wild species missing from Emerald's ordinary tables: Surskit, Roselia, Zangoose, Meditite, Medicham, Lunatone, and Dusclops. Thirty-four slots across 23 tables in 15 maps change; original species remain available.
- Hall of Fame **and** National Dex unlock 108 repeatable postgame wild family/stage roots. All nine starter bases are independently catchable. Habitat choices follow FireRed/LeafGreen and Gold/Silver stage references.
- The acquisition graph reaches **386/386** through catches, evolution, breeding, gifts, and events. This is a source/manifest proof with targeted runtime checks, not a completed playthrough. It assumes successful captures and preservation of finite gifts and one-off Pokémon.
- Twelve solo trade-evolution alternatives: four level-37 evolutions and eight level-ups while holding the usual evolution item. Held items are consumed only on successful evolution. Everstone and cancellation are respected.
- Repeat evolution-item stock, native breeding/incense rules, both Hoenn fossils, Kanto fossil restoration, and branching family paths complete the graph.

## Original events and new discoveries

- A Mauville Pokémon Center attendant locally grants Old Sea Map, AuroraTicket, MysticTicket, and Eon Ticket after Hall of Fame + National Dex. Use the original Lilycove ferry scenes, puzzles, and islands for Mew, Deoxys, Ho-Oh, Lugia, and the Lati counterpart.
- Nine additional visible encounters: Moltres, Articuno, Zapdos, Celebi, Jirachi, Mewtwo, Raikou, Entei, and Suicune. Includes a forest shrine sequence, summit landing, sleeping Jirachi, and a chained beast investigation. Running allows re-entry retry; defeated uncaught additions return after another Hall of Fame clear. Caught additions stay caught.
- The original roaming Lati choice, Regi puzzles, Rayquaza, Groudon/Kyogre, and native caught-state rules remain.
- Trainer Hill adds Forest and Sea and Fire and Stone: two original four-floor/eight-trainer courses with native level scaling, timer, and prizes. Valid imported e-Reader courses take priority. The original two-floor fallback remains selectable.
- An in-cave selector exposes all nine Altering Cave tables. Unown also has postgame collection paths.
- Ticket grants are local mod access. They do not create authentic historical distribution receipts. No QR scanner, copied official card payload collection, or physical accessory compatibility claim is included.

## Return to Hoenn's towns

- **Dewford missing marker:** inspect the beach scrape, locate surveyor Seto's safely assigned Secret Base, follow its mat/footprint/marker clues, and receive the tide-chart lead.
- **Slateport swapped shipment:** investigate two cargo boxes and witnesses, then resolve an optional doubles confrontation to open specialty Ball stock.
- Three independent Slateport counters sell specialty Balls, rare Berries, and evolution items. Reward-gated Liechi, Lansat, and Starf stock follows the corresponding original rewards.
- Master Ball orders cost **¥500,000 upfront** and require **48 real RTC hours**. Full pockets retain the completed order; clock faults preserve the paid receipt and verified elapsed time. Save after ordering and pickup.
- Town follow-ups include Birch's habitat clues, a Route 103 Revive, Route 120 Max Repel, Kanto fossil restoration, friendship and Contest advice, a Sootopolis Big Pearl, dependable Mirage Island access, and an optional Ever Grande veteran battle.
- Repeat Double-Edge (16 BP), Metronome (24 BP), and Explosion (24 BP) lessons unlock after the corresponding original tutor has been used. Replacement Brick Break, Dig, and Rest follow the original receipt gates.
- Five original level-55 friend Secret Base trainers: Sakuma, Shizuku, Rikuto, Gen, and Koharu. Introductions use empty records and available entrances, preserve existing bases, and follow native registration/daily rematch rules.

See the [player guides](README.md#player-guides) for exact locations and gates. Tests cover ordinary save-block replay and targeted mGBA scenarios; a full playthrough and Delta/device behavior remain unverified.
