# Verification and known limits

## Exact release image

| Artifact | Size | SHA-1 | SHA-256 |
| --- | --- | --- | --- |
| Required Japanese base, BPEJ | 16,777,216 bytes | `d7cf8f156ba9c455d164e1ea780a6bf1945465c2` | `33f5610b9186b4add09fef68895deb00f552b997b3d133b5a961e5123506343c` |
| Patched output | 33,554,432 bytes | `021d790c3a79742521e31def2f86f28aa6125c0e` | `265c5c862a4fb9c7a7a93a743abd75ca1cf7784eb22714c262f1344705ed1aee` |

Patch SHA-256: `fac9b6f495554e7017ea23e5dae0c6d23e3ccd8df56426350235b511cea3bb4e`. The [manifest](release.json) also records CRC32 values and coverage totals.

The release BPS was generated with Floating IPS v198 and applied back to the unchanged clean base with the same independent patcher on December 6, 2026. The resulting file matches the existing local output byte for byte. The website's separately implemented BPS decoder also reproduced the exact output in Node.js. It rejected a wrong base, wrong size, corrupted patch, and truncated patch. Visual browser QA remains pending; these are decoder and static-site checks.

## Recorded gameplay checks

All **43** targeted suites in the existing report passed for this exact output on **November 26, 2026**. This packaging task does not claim a new full gameplay run. Recorded checks include compiled ARM/Thumb behavior, text and study rendering, solo acquisition graph, encounters/evolutions/events, guest bases, town shops/quests, and ordinary save/Continue behavior.

The report's mGBA evidence includes Birch's introduction, study navigation, offline battle help and original input restoration, owned Pokédex/catch registration, Route 101 native saving and Continue, plus isolated town fixtures. Fixture scenes are seeded tests and do not constitute a played-through game. Raw development reports, fixture ROMs, private saves, and local paths are excluded from the public payload. Suite names are preserved in the manifest.

## Language coverage

- All 12,950 distinct audited fixed dialogue contexts have authored help.
- 16,478 compiled exact contexts include 13,574 individually authored contexts, 235 authored rule expansions, and 2,669 additional deduplicated finite Frontier bindings. These are not 16,478 independently reviewed conversations.
- Full English references cover 386 Pokédex entries, 26 moves, and 68 battle contexts.
- Grammar covers 7,059 of 19,173 indexed sentence blocks. There are 2,551 unavailable dialogue vocabulary occurrences; suggestions marked `~` are dictionary candidates.
- Generated Easy Chat, arbitrary imported/player-authored text, and general menus lack comprehensive sentence translations. Partial text and ambiguous matches retain explicit fallback behavior. Live link battles do not pause for study help.
- Rapid Pokédex scrolling can briefly blank the overlay during redraw.

## Compatibility and test limits

New screenshot capture on **December 6, 2026** reproduced a crash in the Secret Base coordinator's introduction dialogue in v0.1.0-beta.1. Its route-list message is written into a native 20-byte string variable with an incorrect 254-byte bound, overlapping the destination used by native message expansion. Avoid that coordinator pending a fix. Guest-room screenshots use preinstalled test records; they verify those introductions separately, not the coordinator. The 43 passing suites above are historical targeted results and did not catch this field-rendering failure.

A full playthrough, Delta on iPhone, physical hardware, physical e-Reader communication, a real 48-hour order wait, and physical flash interruption have not been tested. A stable cartridge clock is needed for orders, Berry growth, and daily rematches. A forward clock jump is indistinguishable from elapsed time.

Native save layout is retained; targeted save-block replay and normal save/Continue checks pass. Back up ordinary in-game saves. Old emulator save states are not a supported upgrade path. An older save may need a step or map re-entry for added actors.

The 386/386 acquisition result is a source/manifest dependency proof with targeted runtime checks. It assumes successful captures and preservation of finite gifts and one-off Pokémon. It does not restore previously lost one-off captures. Local ticket grants are not proof of an authentic historical event receipt.

## Distribution checks

Run `python tools/check_distribution.py` to verify patch integrity, manifest agreement, required guides, local website links, and the absence of forbidden game/build artifacts. Run `python tools/package_release.py` to create a patch-and-guide ZIP. Neither command downloads, builds, or packages a game ROM.
