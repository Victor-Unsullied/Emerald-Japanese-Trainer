# Original Secret Base guests

**Known issue in v0.1.0-beta.1:** a new mGBA capture reproduces a crash in the Lilycove coordinator's introduction dialogue. Avoid using that NPC pending a fix. The README's guest-room screenshots use preinstalled test records and do not establish that the coordinator works. The production ROM and published patch have not been changed by this documentation update.

The intended introduction point after the Hall of Fame is the coordinator near Lilycove's ferry: map tile **(13,34)**, just west of the two original ferry attendants. The evolution-item collector is at the Slateport market. National Dex activation is not required for guest introductions. Save normally after successful introductions once the issue above is fixed.

The coordinator introduces five original trainers as ordinary Emerald friend Secret Bases. Each has three level-55 Pokémon, its own Japanese introduction, and existing game furniture. They use the original entrance opening, owner appearance, registration PC, battle/save prompt, party creation and daily rematch rules.

| Guest | Personality | Preferred route | Team |
|---|---|---|---|
| サクマ — Sakuma | Fossil hunter | Route 114 | Omastar, Kabutops, Aerodactyl |
| シズク — Shizuku | Rain researcher | Route 119 | Politoed, Ludicolo, Kingdra |
| リクト — Rikuto | Desert camper | Route 111 | Cacturne, Flygon, Camerupt |
| ゲン — Gen | Minimalist veteran | Route 115 | Heracross, Alakazam, Snorlax |
| コハル — Koharu | Orchard caretaker | Route 120 | Meganium, Tropius, Bellossom |

These are original characters. Their furniture uses passable, single-tile chairs or mats; Gen has one chair. Their original introductions lead into the unchanged native Secret Base owner conversation. Battles follow the original daily reset, so an emulator's RTC settings still affect when another battle becomes available.

The player record and every occupied friend record/location are preserved. Introduction uses only empty friend slots 1–19 and checks all 20 occupied entrance IDs, including the player's. If a preferred route's entrances are occupied, the coordinator tries the remaining entrances from the 75 real locations in a fixed order. The conversation lists each introduced trainer's **actual route**, including any fallback.

If only some slots are free, only that many trainers are introduced; unavailable trainers are reported in Japanese. If all slots are full, nothing is removed. Talking again is safe: existing guest identities are recognized and kept intact. If normal record mixing later replaces an unregistered guest, or you delete its record, the coordinator can introduce it again when space exists. Introduction finalizes the native temporary `NEW` status to ordinary **unregistered**, as the original import flow does. Registration and mixing then follow the normal rules.
