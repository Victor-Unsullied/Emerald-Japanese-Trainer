# Postgame legendary guide

The nine added encounters below require **both Hall of Fame and National Dex**.
They are visible objects you approach and interact with, rather than ordinary
random encounters. Their sprites reuse local Emerald party-icon shapes with
an existing NPC palette; colors are approximate.

| Pokémon | Level | Access |
|---|---:|---|
| Moltres | 60 | Follow the Lavaridge crater clue to the summit hiker on Mt. Chimney. His short flyover/landing scene leaves Moltres visible for a separate optional approach. |
| Articuno | 60 | Shoal Cave's low-tide ice room; the original tide and cave access remain required. |
| Zapdos | 60 | Deep inside New Mauville after completing Wattson's generator quest. |
| Celebi | 50 | Speak to the keeper in Petalburg Woods to register the forest token. Offer it at the nearby stone shrine, hear the cue, then approach Celebi when ready. No clock wait or bag slot is required. |
| Jirachi | 50 | Follow the fallen-star hiker's clue to the deepest Meteor Falls chamber associated with Steven. Discover it sleeping, choose whether to wake it, then choose the encounter. |
| Mewtwo | 70 | The Abandoned Ship's hidden-floor rooms; a research clue is left in the captain's office. Keep the original key/Dive route access. |
| Raikou | 55 | After the generator quest, ask Wattson in his Gym about the surge, then look outside New Mauville on Route 110. |
| Entei | 55 | After visiting Raikou, explore Magma Hideout 4F near the former leader's area. The opened Jagged Pass entrance remains accessible after the story. |
| Suicune | 55 | After visiting Entei, search the Route 119 river near the Weather Institute. Its encounter includes a deterministic rain-clearing cue. |

The beast quest advances when an encounter is visited; it does not require
catching each beast before finding the next. Running away allows another
approach after leaving and re-entering. Defeated uncaught additions return
after another Elite Four/Hall of Fame clear. A caught addition never respawns.
Original map access, object coordinates and normal routes remain intact.

The Celebi sequence is an original Hoenn token-and-shrine event, thematically
inspired by Crystal's GS Ball association. It does not import Ilex Forest,
Crystal artwork, dialogue or exact choreography. The token is a quest registry
held by the keeper, rather than a new item replacing an original item slot.
Declined offerings and exhausted sprite allocation do not consume access.

The Moltres scene uses a bounded native task to move its existing object sprite
over 48 frames and restore the offsets before recording its landing. It does
not start a battle automatically or alter the camera/map position. Jirachi's
quiet discovery has a separate sleeping/wake cue. Later-game discovery pacing
was compared using official [Crown Tundra exploration material](https://swordshield.pokemon.com/en-us/expansionpass/the-crown-tundra/)
and [BDSP's Jirachi encounter description](https://diamondpearl.pokemon.com/en-us/shop/other-games-bonus/);
the scenes, scripts, teams, assets and wording here are original to this local
integration or reused from local Emerald.

The original Lati TV choice still selects the vanilla roaming Pokémon. The
counterpart remains on Southern Island through the Eon Ticket. Old Sea Map,
AuroraTicket and MysticTicket keep their original ferry introductions, island
puzzles and encounters. The Regi puzzles, Rayquaza, Groudon/Kyogre hunts, and
native legendary scripts are preserved. See [OFFLINE_GUIDE.md](OFFLINE.md)
for the ticket attendant and original island levels.

Unown is ordinary postgame collection depth in Desert Underpass, with its
original personality-derived forms. Forms count as one of the 386 species.
Altering Cave also retains its separately selectable original alternatives.
