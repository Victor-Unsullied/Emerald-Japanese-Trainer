# Screenshot provenance

`box-art.jpg` is the unchanged artwork supplied by the project owner, displayed at the top of the repository README and included in the release bundle. Its cover title is **Emerald Fluent Frontier Version**. It is fan-made artwork, separate from the gameplay screenshots below.

Notes and Words are rendered tile previews produced by the exact release build's verification suite. Grammar is a captured mGBA battle-study fixture frame for SHA-1 `021d790c3a79742521e31def2f86f28aa6125c0e`. These illustrate real study output; they are targeted test scenes, not evidence of a full playthrough.

## Gameplay captures

All gameplay images below are unchanged mGBA captures for the same release build. The fixtures use newly initialized test data and never load personal saves. Only PNG screenshots are distributed; fixture ROMs, game source, and save data remain outside this repository.

| Image | Scene and source evidence |
| --- | --- |
| `npc-dialogue.png` | Dewford Tooru interaction, town fixture frame 270, with the Japanese page fully typed |
| `npc-study.png` | The same interaction, frame 330, after R opens study help and A reveals English |
| `npc-resume.png` | The same interaction, frame 390, after B closes help, retaining the same dialogue page |
| `names-player.png` | Native Trainer Card, isolated name-capture fixture frame 750; entered player name ユウキ |
| `names-nickname.png` | Native party menu, isolated name-capture fixture frame 600; Pikachu nicknamed ミツル and a default-named Bulbasaur |
| `names-battle.png` | Existing battle-healthbox fixture frame 840; default English names in a live Japanese battle menu |
| `gameplay-specialty-shop.png` | Slateport stock fixture frame 600; the recovered-shipment gate is seeded to show the added Ball counter |
| `gameplay-master-ball-order.png` | Slateport order fixture frame 1080; dealer reports a 48-hour remaining wait after native payment |
| `legendary-articuno-field.png` | Isolated postgame Articuno fixture frame 300; Japanese approach dialogue in Shoal Cave |
| `legendary-articuno-battle.png` | The same fixture, frame 1500; native level-60 Articuno battle entered from its added field object |
| `legendary-jirachi-discovery.png` | Isolated Jirachi fixture frame 600; original sleeping/wake-choice dialogue in Meteor Falls |
| `secret-base-sakuma.png` | Guest-room fixture frame 360; Sakuma's Japanese introduction, with his record preinstalled through the native importer |
| `secret-base-shizuku.png` | Guest-room fixture frame 360; Shizuku's Japanese introduction, with her record preinstalled through the native importer |
| `trainer-hill-forest-sea.png` | Trainer Hill fixture frame 960; Forest and Sea highlighted, followed by a successful native selection with course value 1 |
| `trainer-hill-fire-stone.png` | Trainer Hill fixture frame 1020; Fire and Stone highlighted, followed by a successful native selection with course value 2 |

The new name fixtures only initialize player/party data and enter ordinary menus in a disposable ROM copy. They do not replace menu rendering or change the production ROM. These scenes do not establish a complete quest playthrough, a real 48-hour wait, or device compatibility.

The postgame fixtures likewise initialize Hall of Fame/National Dex state and enter actual maps. Guest scenes initialize completed Secret Base tutorial state, the current-base selection, and one native friend record. The coordinator is deliberately excluded from those previews because a separate capture reproduced its route-list message crash; that limitation is recorded in the README, guest guide, and verification notes. No patched coordinator or other gameplay fix is represented in these images.

The favicon is an original geometric emerald. Screenshots include game material belonging to its respective rights holders and are not a separately licensed asset pack.
