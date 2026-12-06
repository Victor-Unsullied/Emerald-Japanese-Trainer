# Emerald Japanese Trainer

<p align="center">
  <img src="docs/assets/box-art.jpg" alt="Fan-made Emerald Fluent Frontier Version box art showing Rayquaza studying Japanese" width="640">
</p>

<p align="center"><strong>Emerald Fluent Frontier Version</strong><br>Fan-made box art for a Japanese-learning adventure in Hoenn.</p>

Learn Japanese while exploring Hoenn. This fan-made enhancement keeps the Japanese game text and adds contextual English help, vocabulary, grammar, and a solo path to all 386 species.

**[Download v0.1.0-beta.1](https://github.com/Victor-Unsullied/Emerald-Japanese-Trainer/releases/tag/v0.1.0-beta.1)** · **[Study screenshots](#japanese-study-help)** · **[Gameplay screenshots](#names-and-gameplay-screenshots)** · **[How to patch](#how-to-patch-your-japanese-emerald-rom)** · **[All features](FEATURES.md)**

This repository distributes a **BPS patch**, player documentation, screenshots, and website/packaging tools. Supply your own clean Japanese Pokémon Emerald dump. Base ROMs, patched ROMs, the Pokémon disassembly, and extracted game assets are excluded. The development checkout remains separate.

## Japanese study help

Press **R** to open help for the Japanese text on screen, then **Start** to switch between **Notes**, **Words**, and **Grammar**. Press **A** in Notes to reveal English, or **B** to return to the game.

| Notes | Words | Grammar |
| --- | --- | --- |
| <img src="docs/assets/study-notes.png" width="240" alt="Notes tab showing Japanese Pokémon Center dialogue, its English translation, and a phrase explanation"> | <img src="docs/assets/study-words.png" width="240" alt="Words tab showing vocabulary, particles, and meanings from Birch's Japanese welcome"> | <img src="docs/assets/study-grammar.png" width="240" alt="Grammar tab explaining とびだしてきた as motion toward the speaker and past tense during a wild encounter"> |
| Reveal a translation and explore selected phrases, readings, and meanings. | Study the selected sentence's vocabulary and particles, with readings and English glosses. | See how constructions and verb endings shape the sentence's meaning. |

These images show actual study output from the release's rendered previews and mGBA verification scenes. Read the [study guide](guides/STUDY.md) for all controls, coverage, and known limits.

### From NPC dialogue to study help

Let the dialogue page finish typing, then press **R**. Help opens for that page. Press **A** to reveal its English translation; **B** closes help and returns to the same conversation without advancing it.

| Read the NPC's dialogue | Open study help | Return to the conversation |
| --- | --- | --- |
| <img src="docs/assets/npc-dialogue.png" width="240" alt="Tooru introduces himself in Japanese and describes the missing Route 106 trail marker in Dewford"> | <img src="docs/assets/npc-study.png" width="240" alt="Notes opens for Tooru's exact dialogue, showing its English translation and the word for spelunker"> | <img src="docs/assets/npc-resume.png" width="240" alt="After closing study help, the original Japanese dialogue remains on the same page in Dewford"> |
| Tooru's added Dewford mystery begins with a missing trail marker. | The overlay explains the text you just read, including vocabulary from the quest. | Close help when ready and continue the original interaction. |

## Names and gameplay screenshots

Your **player name and custom Pokémon nicknames stay as entered**. Default species names and supported place/major character names use their English localizations, while dialogue and moves remain Japanese.

| Player name preserved | Custom nickname preserved | English species names |
| --- | --- | --- |
| <img src="docs/assets/names-player.png" width="240" alt="Native Trainer Card retaining the entered Japanese player name ユウキ"> | <img src="docs/assets/names-nickname.png" width="240" alt="Party screen retaining Pikachu's custom nickname ミツル beside a default-named BULBASAUR"> | <img src="docs/assets/names-battle.png" width="240" alt="Native battle displaying TORCHIC and ZIGZAGOON in English while the command prompt remains Japanese"> |
| The entered name **ユウキ** is kept on the Trainer Card. | **ミツル** remains the Pokémon's chosen nickname; the other party member displays **BULBASAUR**. | **TORCHIC** and **ZIGZAGOON** appear in the original battle interface. |

### More to do around Hoenn

| Slateport specialty Ball counter | Master Ball special orders |
| --- | --- |
| <img src="docs/assets/gameplay-specialty-shop.png" width="320" alt="Added Slateport specialty counter selling Net, Dive, Nest, Repeat, Timer, Luxury, and Premier Balls through the native Japanese shop menu"> | <img src="docs/assets/gameplay-master-ball-order.png" width="320" alt="Added Slateport dealer saying a Master Ball order will take another 48 hours"> |
| Recover the swapped shipment to open the added specialty stock. The native shop shows each Ball's price and description. | Pay **¥500,000** for an order, then wait **48 real cartridge-clock hours**. The dealer reports the remaining wait. |

The Dewford mystery above and these counters are part of the [added town content](guides/TOWNS.md). The build also includes [solo collection paths](guides/SOLO.md), [legendary encounters](guides/LEGENDARIES.md), and [Secret Base guests](guides/GUESTS.md).

These gameplay captures come from mGBA running isolated test scenes for the release build, using initialized test data rather than a personal save. They show actual game output; they do not represent a full playthrough or a tested 48-hour wait.

## How to patch your Japanese Emerald ROM

You need your own clean Japanese Emerald dump, the release's `.bps` file, and a BPS patcher. The patch cannot run as a game by itself.

1. Prepare an unmodified **Japanese Emerald** `.gba`, game code **BPEJ**, **16,777,216 bytes (16 MiB)**. Extract it first if it is inside a ZIP. English/USA and previously patched ROMs are incompatible.
2. Check the base SHA-1: **`d7cf8f156ba9c455d164e1ea780a6bf1945465c2`**. On Windows, run `Get-FileHash -Algorithm SHA1 -LiteralPath 'your-emerald.gba'` in PowerShell. You can also compare the SHA-1 displayed by Rom Patcher JS after selecting your ROM.
3. Open the [beta release](https://github.com/Victor-Unsullied/Emerald-Japanese-Trainer/releases/tag/v0.1.0-beta.1) and download **`Emerald-Japanese-Trainer-v0.1.0-beta.1.bps`**. The optional release ZIP also contains this patch and the guides. GitHub's automatic source archives are the repository files, not a playable ROM.
4. Open [Rom Patcher JS](https://www.marcrobledo.com/RomPatcher.js/). Under **ROM file**, select your clean Japanese `.gba`. Under **Patch file**, select the downloaded `.bps`.
5. Leave checksum validation enabled and choose **Apply patch**. Save the generated `.gba` separately from your clean dump. If the patcher reports a mismatch, recheck the base edition, size, and SHA-1; do not bypass the error.
6. The patched output must be **33,554,432 bytes (32 MiB)**, SHA-1 **`021d790c3a79742521e31def2f86f28aa6125c0e`**, SHA-256 **`265c5c862a4fb9c7a7a93a743abd75ca1cf7784eb22714c262f1344705ed1aee`**.
7. Open that generated `.gba` in a GBA emulator. Enable a working cartridge clock for timed features. Press **R** for study help, **A** to reveal English, **Start** to change tabs, and **B** to return to the game.

For an offline alternative, use [Floating IPS](https://github.com/Sir-Walrus/Flips): choose **Apply Patch**, select the `.bps`, select your clean Japanese `.gba`, and choose a new output filename. The same base and output checksums apply.

Back up ordinary in-game saves before updating. This repository does not supply a base ROM or a pre-patched ROM.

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
