# Town mysteries, shops, and rewards

All additions below require the **Hall of Fame**. National Dex, generator, Devon Scope, and original reward gates apply where stated. Keep a stable cartridge clock and save normally after purchases and rewards.

## Dewford: the missing trail mark

1. Speak to spelunker **Tooru** in Dewford, at `(10,3)`. He walks north, then leaves toward Route 106. Speak to him there at `(67,17)`, or inspect the scrape marker at `(66,16)`.
2. The scrape clue names the actual route of surveyor **Seto's Secret Base**. Use the normal Secret Power/base mechanics to open that entrance. Route 106 has no original base entrance; Seto uses an available mainland site, preferably Route 114 or 116.
3. Inside Seto's base, inspect the **shifted mat**, **damp footprints**, and **survey marker**, in that order. A footprint effect marks the trail.
4. Talk to Seto for the tide-chart clue. His battle is optional. Then ask the Mossdeep Space Center 1F scientist for the low-tide Shoal Cave/Articuno lead.

Seto uses only an empty friend-base record and an unoccupied entrance. Existing player, imported, and guest bases are preserved. If records or entrances are full, free a site/record and revisit the scrape clue. Clues do not occupy Bag slots. Original trendy-phrase and Feebas mechanics remain.

## Slateport: swapped shipment

Inspect the cargo box beside the specialty Ball dealer at `(28,16)`. The rare-ball shipment contains toy balls. Question the dock worker at `(27,28)` and market witness at `(17,33)`. Inspect the second cargo label at `(32,28)` to follow the trail to an original comic trio at `(19,32)`.

The leader offers a doubles confrontation with three **level-52 Pokémon**. Win to recover the shipment and open the Ball counter. Declining, having fewer than two usable Pokémon, losing, leaving, or reloading keeps the quest recoverable. It does not repeat after completion.

## Three independent Slateport counters

| Counter | Location and gate | Stock |
| --- | --- | --- |
| Specialty Balls | `(27,17)`; Hall of Fame and recovered shipment; approach from the north | Net, Dive, Nest, Repeat, Timer, Luxury: ¥10,000 each; Premier: ¥2,000 |
| Berry shipment | `(13,37)`; Hall of Fame; independent of the Ball quest | Ganlon, Salac, Petaya, Apicot: ¥20,000 each |
| Evolution items | `(13,49)`; Hall of Fame and National Dex | King's Rock, Metal Coat, Dragon Scale, Up-Grade, DeepSeaTooth, DeepSeaScale: ¥2,000 each |

Specialty Ball prices are ten times the original Japanese base price, only at this counter. Safari Balls remain Safari-only. Existing stalls, Powder Jar, Berry Powder redemption, and Energy Guru TV sales retain their normal behavior. The evolution collector was moved from Lilycove; the ferry and guest-base coordinator remain there.

The Berry counter adds **Liechi, ¥20,000**, after this build records a successful harvest from the original Mirage Island Liechi tree. **Lansat and Starf, ¥25,000**, appear only after receiving the corresponding original rewards from Scott. These stocks are repeatable and do not bypass the original rewards.

The original Secret Power merchant at `(11,47)` keeps Hidden Power and Secret Power. After the Hall of Fame, he also replaces previously acquired **Brick Break, Dig, and Rest**, including spent copies, using the original receipt conditions.

## Master Ball special orders

The specialty Ball dealer takes **¥500,000 upfront** and prepares one Master Ball in **48 real cartridge-clock hours**. Hours remaining round up. All sales at this Ball counter close while the order is pending, clock-faulted, or ready but uncollected. The other counters stay open.

Save normally after ordering and pickup. A full Ball pocket keeps the completed order reserved without another charge. Successful pickup clears the receipt, and another order may then be placed. There is no lifetime order limit. Original Master Ball sources remain.

- Invalid/missing clock before payment: no charge or order.
- Invalid, backward, or reset clock after payment: paid receipt and verified elapsed time are preserved. Once the clock works, confirm resuming the remaining wait without another fee.
- A ready order remains ready even if the clock later fails.
- Corrupt receipt data blocks pickup and new payment rather than guessing; restore a consistent ordinary save.

The game cannot distinguish a forward clock jump from genuinely elapsed time. A cached startup RTC error may require a restart after fixing the emulator clock. **Delta on iPhone and a real 48-hour wait have not been tested.**

## Town follow-ups

All rows also require the Hall of Fame.

| Place / actor | Addition and extra requirement |
| --- | --- |
| Littleroot, Birch's lab | With National Dex: one uncaught habitat clue drawn from 97 checked candidate roots |
| Oldale Potion clerk | Conversation leads to a one-time Revive on Route 103 at `(14,10)`; full-Bag retry |
| Petalburg, Wally's house | Lead to the existing Celebi keeper/shrine |
| Rustboro, Devon 2F fossil scientist | Lead to the Route 114/Fossil Maniac survey |
| Fallarbor area, Fossil Maniac tunnel | With National Dex: restoration at Route 114 `(16,16)` supplies uncaught Omanyte, then Kabuto, at level 20; party/PC receipt and retry |
| Mauville Gym, Wattson | After the original generator quest: surge clue leading into the existing Raikou/Zapdos investigation |
| Verdanturf friendship rater | Additional friendship advice for the lead Pokémon; original rating remains |
| Lavaridge hot spring | Clue to the Moltres summit encounter |
| Fortree local | After obtaining the Devon Scope: lead to a one-time Max Repel on Route 120 at `(7,20)`; full-Bag retry |
| Lilycove Contest Lobby artist | Advice based on the lead Pokémon's highest Contest condition; original Blend Master remains |
| Mossdeep Space Center 1F scientist | After the Dewford tide chart: low-tide Shoal Cave clue; otherwise points back to the surveyor |
| Sootopolis exterior local | One-time Big Pearl; full-Bag retry |
| Pacifidlog House 5, Mirage watcher | Permit for dependable original Mirage Island on Route 130; original Liechi harvest remains necessary |
| Ever Grande, Victory Road side, veteran at `(17,43)` | Optional battle: Hariyama, Breloom, Altaria at level 60; one-time Revive prize with full-Bag retry |
| Battle Frontier Lounge 7, expert at `(1,3)` | Repeat Double-Edge for 16 BP, Metronome for 24 BP, and Explosion for 24 BP, each after using its original tutor |

The fossil survey skips already-owned roots and remains available when the party and PC are full. It does not introduce a fossil-mining system.

The Mirage watcher can tend an **empty original Liechi tree** back to ripe until this build records the first successful harvest. A nonempty tree is never overwritten. A full-Bag harvest failure does not unlock the shop stock. Older saves cannot prove a historical harvest: harvest the original patch again to unlock repeat Liechi sales.

The veteran is a single optional battle. Repeat BP lessons use the native learning flow and charge only for successful learning; cancellation or no compatible Pokémon costs no BP. Existing Wally/League battles, BP tutors, ribbons, rewards, Beldum, Kecleon, and ordinary access remain.

## Saves and limits

Native save layout is preserved. An older ordinary save may need a step or map re-entry to spawn newly added actors. Targeted Continue/save-block and mGBA fixtures passed; no full playthrough, Delta device test, or real 48-hour wait was performed. Back up in-game saves and avoid migrating via old emulator save states. See [verification](../VERIFICATION.md).
