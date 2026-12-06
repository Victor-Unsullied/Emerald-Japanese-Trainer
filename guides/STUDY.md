# Study controls and coverage

Japanese dialogue, Pokédex text and moves remain Japanese. Pokémon species
names display in English, including existing unmodified default nicknames;
custom nicknames are preserved. Hoenn towns, routes, many landmarks and major
characters use their English localization in supported displays. The study
overlay can still show their Japanese spellings for reference.

Press **R** for help. It pauses the current screen before either main callback
runs. **B** or **R** closes help; release the buttons to resume. **Select+R**
passes the original R input through. Press the modifier and R together; the
modifier is removed from the forwarded input so it does not also trigger a
Select action. L retains its original function outside help, including the
original L=A setting. These are normal GBA buttons available
in Delta; no touchscreen, network, or additional button is required.

| Inside help | Action |
|---|---|
| A | Reveal or hide the English translation in Notes |
| Left / Right | Select a phrase in Notes or a sentence in Words and Grammar |
| Up / Down | Scroll the current explanation |
| L | Cycle the selected phrase's notes, spelling and readings, rōmaji, seen examples, and Gen III move effect when available |
| Select | Cycle current text and up to eight recent pages |
| Start | Cycle Notes, Words, and Grammar |
| Select+Start | Open dictionary credits. Press Start to return |
| B / R | Close without advancing dialogue or selecting a battle action |

The highlighted, underlined tab at the top identifies the current page. **Words** lists
words and particles with English meanings and readings. **Grammar** explains
forms in the same selected sentence, including what changes when endings attach
to a verb. Use **Left / Right** to change sentences or **Up / Down** to scroll.
A line wrap stays part of the same sentence. **Select** switches to recent text.

Grammar cards show the Japanese expression, the construction, and an English
breakdown. For example, the Pokémon Center offer breaks down `やすませて
あげますか` into the causative, the offer to do something for another, and the
polite question ending. Cards combine 312 exact authored notes with existing
phrase notes and checked verb forms. They cover 7,059 of 19,173 indexed sentence
blocks, including 6,624 dialogue, 347 Pokédex, 26 move, and 62 battle-message
sentences. Partial and unmatched text keeps its Japanese visible and reports
missing grammar coverage.

The vocabulary review uses the Japanese sentence and its English meaning to
resolve homophones, contractions, word boundaries, names, and particles. Hand
reviewed glosses take precedence. A `~` marks a dictionary suggestion, including
suggestions supported by the English context. The vocabulary list still shows
“gloss unavailable” where a word could not be established reliably. Player names
remain names even when their spelling matches an ordinary Japanese word.

The review audit records each of the
11,138 previously unavailable spans. It marks 8,596 as resolved. The new build
has 2,551 unavailable occurrences in dialogue and zero in the compiled Pokédex,
move and battle references. The release summary separates reviewed cards from
dictionary suggestions. The vocabulary tables cover 19,173 sentence blocks
with 9,131 reviewed cards across 5,710 exact pages.

Recent text is **session-only**. It resets
when the native game heap resets, including returning to the title or reloading.
Emerald also rebuilds that heap when entering battle.
The overlay does not change the save format. Reading time pauses the Trainer Hill score
timer and game RNG; normal audio and the ordinary play-time clock continue.

## What is contextual

- **NPC dialogue:** captures the native printer's actual expanded source,
  consumed characters, active clear-page or scrolling boundary. Player names
  and English species tokens are decoded from the displayed text. Finished
  dialogue pages enter recent history.
- **Introduction and phone:** Birch's new-game speech uses its native live
  callback/task/window before the overworld exists. Scripted and menu phone
  calls use the actual call's active window and exact scrolling frame; an
  ended call cannot leave stale help active.
- **Pokédex:** open an owned Pokémon’s information page and press **R**. Help
  also opens on the newly caught Pokémon’s registration screen. It works as
  soon as the new description has fully faded in, including while the cry is
  playing. **A** shows English and **Start** switches study tabs. Seen-only
  entries, stale pointers, other pages and closing states stay excluded.
- **Battle:** press **R** during an offline battle for the current battle
  message or the active “What will [Pokémon] do?” prompt. Open **Fight** and
  highlight a move to study its Japanese name and normal description. **Select**
  recalls recent battle text. **B** or **R** returns to the same input position.
  Selected move help requires one unambiguous normal move controller. During
  targeting or animation, available battle messages remain in recent text.
  Live link battles continue without a local study pause.

The selected move's description is an explicit reference opened by help; the
ordinary battle menu does not already display that entire description. The
linguistic meaning and the **Gen III game effect** have separate explanations.
For example Thunderbolt uses its Gen III 95 power, rather than later values.

## Coverage and limits

The exact compiled totals and context IDs are in
data/study_coverage.json. The fixed native dialogue
inventory contains 5,616 decoded script/trainer strings and 11,630 visible wait
frames. Its **10,677 distinct language contexts** exclude four explicitly
documented nonlinguistic records that remain in the decoder test corpus.
Variable labels and adjacent name fields are normalized. A native-code audit
adds fixed contact calls, Birch's assembled rating calls, TV programs, Tower
partners, all fixed apprentice personalities, Pyramid hints, service NPCs and
the Move Relearner. The combined evidence-backed target is **12,950 distinct
dialogue contexts**. All are authored; the release test requires zero gaps.
The manifest records
remaining authoring work; the release test refuses an incomplete inventory.
The completed build has **16,478 compiled exact contexts and 16,851 selected
phrase notes**: 13,574 individually authored contexts, 235 explicitly authored
rule expansions and 2,669 additional deduplicated Frontier bindings. This total
also includes the reference slices described below; it is not a claim of
16,478 independently reviewed conversations. The neutral dictionary adds
6,983 lexical forms, counted separately from translations.
All 27 introduction frames and the added local quest/counter text are also
annotated. These are original agent-authored translations checked against
local ROM text. No external machine-translation model or online translation
service was used.

Frontier eligibility lists have a separate finite binding proof: 20 source
strings, all 1,024 caught-species subsets, and 5,276 concrete page records.
Their English follows authored list/grammar rules; these are not thousands of
independently authored translations. Coverage reports separate their
deduplicated contribution from individually authored contexts.
Ninety-nine Pyramid number/direction variants, 97 habitat clues, three original
Berry-flower adverbs and 36 fixed Storyteller achievement clauses also use
explicitly authored rules. These are reported separately from individually
authored contexts. Fixed templates keep inserted player text, names and Japanese phrases
as actually displayed. When a revealed translation contains such native text,
the UI says “Inserted text kept as displayed.” It does not guess translations
for generated Easy Chat phrases or arbitrary nicknames.

Fixed script/trainer dialogue is distinct from generated Easy Chat combinations,
dynamic interviews, arbitrary imported text and menu labels. The 34 deferred
loadword and three buffer fragments found by extraction are recorded separately,
not falsely treated as complete dialogue pages. Dex and move getters support
all native records. Full English references cover **386 Dex entries, 26 moves,
68 battle contexts**, plus translated trainer speeches. The native save prompts
also have English help, including the player name on successful saves.

Each reviewed context has a natural English translation plus original phrase
notes: vocabulary, ordinary kanji spelling when useful, kana readings,
dictionary forms, conjugations, particles, clause relationships, omitted
subjects and register as applicable. Each page has selected phrase notes,
rather than an explanation of every token. Kana in the game is never replaced.

Ordinary dictionary lookup remains available alongside exact translations:
move Right past the authored phrases to **WORD**. The local lexicon contains
6,983 forms selected from JMdict. Use **Select+Start** for source and license
credits.
Source provenance is in study_lexicon.json and the
license in STUDY_LEXICON_LICENSE.md.

For a complete line with no English translation, **A** shows “Translation
unavailable.” Dictionary lookup uses matches in the visible text. Static pages
use indexed exact lookup;
dynamic matching retains original source/page identity, accepts up to four
bounded fields, checks repeated values agree and rejects ambiguous partitions.
All 1,868 dynamic native source/page aliases retain provenance after prose
deduplication. A proved finite binding with fewer remaining fields takes
precedence over its own source's generic template; equally specific ambiguous
matches still reject translation. Birch's assembled RAM calls use only the
small audited phone-pattern family when a single source identity is unavailable.
Name-only templates require source identity. Unknown control/glyph decoding
suppresses explanations. An additional example comes
only from a different line already captured in this session, never unseen ROM
dialogue.

Opening while a page is still typing gives vocabulary for the fragment and
asks you to close help so it can finish. It does not complete the text or borrow
a different full sentence's translation. A fragment in recent text retains its
incomplete status.

The UI uses a locally generated subset of the installed MS Gothic font for
dictionary kanji. The original game graphics/font are unchanged. The atlas,
reviewed annotations and game-character mapping compile into ROM; no online
dictionary is queried while playing.


## Verification limits

This guide describes the initial public beta. Targeted checks passed for the exact release image; a full playthrough, Delta/iPhone, and physical hardware remain unverified. See [verification](../VERIFICATION.md). Rapid Pokédex scrolling may briefly blank the overlay while it redraws.
