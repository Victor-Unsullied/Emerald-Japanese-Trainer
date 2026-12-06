# Contributing

Report issues using the repository's Issues page. Include the release version, emulator/version, ordinary in-game save or fresh-game status, location, expected behavior, actual behavior, and reproduction steps. For study issues, quote the visible sentence and explain the translation/reading/grammar concern.

Do not attach ROMs, base-ROM download links, disassembly/source dumps, extracted game assets, personal saves, or private cloud links. A short screenshot or description is usually sufficient.

This is a distribution repository. Gameplay development remains in a separate local checkout. Website, guide, release-manifest, and packaging improvements are welcome here. `python tools/check_distribution.py` validates the tracked payload, links, and patch checksums; it never fetches a base ROM.

To reproduce a public release locally, obtain the exact clean Japanese base independently, apply the BPS with a checksum-validating patcher, and compare the resulting hashes in `release.json`. The repository does not rebuild the game from source.
