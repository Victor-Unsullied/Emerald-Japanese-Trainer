# Offline progression and Japanese Emerald features

This build adds local ways to obtain trade evolutions, visit the original ticket islands, and use Japanese Emerald's Trainer Hill and Altering Cave content. The new attendants speak Japanese. For the optional reading and grammar overlay, start with [STUDY.md](STUDY.md).

“National Dex” below means Professor Birch's Pokédex mode upgrade. Hall of Fame means completing the Elite Four and Champion sequence.

## Where to go

| Feature | Player entry point | Unlock |
| --- | --- | --- |
| Four island tickets | New attendant inside **Mauville City's Pokémon Center, 1F**, near the PC, tile `(3,5)` | Hall of Fame **and** National Dex |
| Evolution items | Separate **Slateport market counter**, tile `(13,49)` | Hall of Fame **and** National Dex |
| Trainer Hill course choice | New gentleman on the left side of the **Trainer Hill entrance lobby**, tile `(7,14)` | Hall of Fame **and** National Dex; finish any active challenge first |
| Altering Cave choice | New gentleman **inside Altering Cave near its entrance**, tile `(16,20)` | Hall of Fame **and** National Dex |

These are separate NPCs. The Mauville attendant gives tickets; the Slateport collector sells evolution items. The original ferry sailor remains the person who takes you to the islands. The collector was moved from Lilycove, without a duplicate; the guest-base coordinator remains there.

## The twelve trade evolution alternatives

These alternatives are available throughout the game. Gain a normal level with the source Pokémon in your party. The first four evolve at level 37 or on a later level-up; the other eight evolve on their next level-up while holding the listed item.

| Source | Result | Local requirement |
| --- | --- | --- |
| Kadabra | Alakazam | Level 37 or higher |
| Machoke | Machamp | Level 37 or higher |
| Graveler | Golem | Level 37 or higher |
| Haunter | Gengar | Level 37 or higher |
| Poliwhirl | Politoed | Hold **King's Rock**, then level up |
| Slowpoke | Slowking | Hold **King's Rock**, then level up |
| Onix | Steelix | Hold **Metal Coat**, then level up |
| Scyther | Scizor | Hold **Metal Coat**, then level up |
| Seadra | Kingdra | Hold **Dragon Scale**, then level up |
| Porygon | Porygon2 | Hold **Up-Grade**, then level up |
| Clamperl | Huntail | Hold **DeepSeaTooth**, then level up |
| Clamperl | Gorebyss | Hold **DeepSeaScale**, then level up |

Give the item to the Pokémon using **Hold**. The new held-item methods trigger when a level is gained. A successful evolution consumes that held item when the species change is committed. Looking up an evolution target or canceling the evolution leaves the item intact. An Everstone blocks the added level-up methods.

The held-item branch has priority over an ordinary level evolution. In particular, a Slowpoke holding King's Rock becomes Slowking on its next level-up, including at level 37 or above. Without that item, its original Slowbro level evolution remains available. Poliwhirl's Water Stone evolution into Poliwrath also remains available. Clamperl's held item selects Huntail or Gorebyss. Ordinary evolution rules and normal trade evolutions remain available; for the twelve rules above, normal trading also defers held-item consumption until the successful species commit.

### Repeatable item collector

After Hall of Fame and the National Dex, speak to the Slateport market collector. He sells all six required item types for **2,000 in-game money each**, on repeat visits:

| Item | Evolutions it supports |
| --- | --- |
| King's Rock | Poliwhirl → Politoed; Slowpoke → Slowking |
| Metal Coat | Onix → Steelix; Scyther → Scizor |
| Dragon Scale | Seadra → Kingdra |
| Up-Grade | Porygon → Porygon2 |
| DeepSeaTooth | Clamperl → Huntail |
| DeepSeaScale | Clamperl → Gorebyss |

His special price applies only to his own stock while his shop is open. Other shops retain their normal prices.

## Tickets and the original island scenes

After the Hall of Fame and National Dex upgrade, talk to the new Mauville Pokémon Center 1F attendant. Each ticket has a separate local claim record. If you already hold a ticket, the attendant enables its destination without adding a duplicate. If the Bag fills partway through, free some space and speak to the attendant again to receive the remaining tickets.

Then take the tickets to the **original sailor inside Lilycove's ferry terminal**:

| Ticket | Destination | Original encounter |
| --- | --- | --- |
| Old Sea Map | Faraway Island | Mew, level 30 |
| AuroraTicket | Birth Island | Deoxys, level 30; original triangle puzzle |
| MysticTicket | Navel Rock | Ho-Oh and Lugia, level 70 |
| Eon Ticket | Southern Island | The Lati counterpart, level 50, holding Soul Dew |

The original ferry introductions, island scripts, puzzles, and encounter creation routines remain in use. The Old Sea Map's first-visit scene is retained. Southern Island follows the original TV color/roamer choice and supplies its counterpart. Existing caught, defeated, arrival, and first-time ferry scene flags are preserved; asking for tickets does not reset those events.

These are **local mod grants**. They do not import a historical Wonder Card or mark an authentic distribution receipt. The distinction matters especially for **AuroraTicket**: Birth Island's scenario exists in the Japanese ROM, but the historical AuroraTicket distributions did not support Japanese Emerald. Enabling that scenario is a local restoration. The Old Sea Map did have a Japanese Emerald distribution. Additional legendary encounters have separate placement and retry rules. The broader encounter guide is solo completion.

## Trainer Hill course selector

Visit Trainer Hill on Route 111 after the Hall of Fame and National Dex upgrade. Speak to the added lobby gentleman before starting a challenge. His Japanese menu offers:

| Menu label | Course |
| --- | --- |
| `もとの コース` | Original ROM fallback: two floors and four trainers |
| `もりと うみ` | Forest and Sea: four floors and eight newly authored trainers |
| `ほのおと いわ` | Fire and Stone: four floors and eight newly authored trainers |

The new courses reuse the two verified original Japanese floor layouts across four floors and supply original trainer teams. They use the native timed challenge, party construction, and prize system. Opponent levels scale to the highest level in your party. json](data/offline_courses.json).

**A valid imported e-Reader course always takes priority.** The selector changes only the fallback used when the original loader finds no valid imported course. It does not erase or replace the imported save sector. Course switching is blocked during an active challenge. Changing the fallback course identity invokes the original result reconciliation, which resets the recorded best time for that changed course.

The original product used **Card e-Reader+ physical dot-code cards**. It was not a QR-code feature. Nintendo's original arrangement required two GBA systems, a link cable, the reader, and Emerald; up to eight trainer cards could create a four-floor challenge. See the [official Japanese Pokémon Battle Card e+ Emerald page](https://www.pokemon.co.jp/game/other/eplus-emerald/). This build supplies two local course alternatives and preserves the original import path; hardware/card import has not been tested end to end.

## Altering Cave's nine configurations

Inside Altering Cave, speak to the added gentleman near the entrance. After the Hall of Fame and National Dex upgrade, choose the named configuration directly. You can change it on later visits; cancel leaves the selection intact.

| Menu label | Original configuration | Original levels |
| --- | --- | --- |
| `ズバット` | Zubat | 6–16 |
| `メリープ` | Mareep | 3–13 |
| `クヌギダマ` | Pineco | 19–29 |
| `デルビル` | Houndour | 12–22 |
| `ヒメグマ` | Teddiursa | 6–16 |
| `エイパム` | Aipom | 18–28 |
| `ツボツボ` | Shuckle | 18–28 |
| `オドシシ` | Stantler | 18–28 |
| `ドーブル` | Smeargle | 18–28 |

The original selector and nine table paths remain in use. The postgame encounter expansion also applies: the Zubat configuration includes the manifest's **5% Unown encounter at levels 25–35**. See postgame_encounters.json for that allocation. The other eight alternate species tables retain their original encounters. Choosing a configuration changes the local selector; it does not claim that an official event was received.


## Preserved Japanese-version paths and limits

Native Mystery Gift, record mixing, RAM scripts, the legacy Mystery Event Battle Tower trainer path, and the Enigma Berry parser remain in the game. There is no new offline card importer or copied official distribution payload collection. A physical e-Reader exchange and compatibility with every historical card have not been tested. Trainer Hill uses original floor layouts and newly authored teams; it does not reproduce the physical illustration-card collection or provide a QR scanner.
