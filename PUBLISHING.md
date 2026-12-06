# Publishing and maintaining this distribution

This repository contains the patch, player guides, artwork, supporting code, and optional website source. Public delivery uses the GitHub beta release and README patching tutorial. A separate GitHub Pages deployment is not required. No game ROM or disassembly should be committed.

## Validate and upload

Run these from this distribution checkout:

```text
python tools/check_distribution.py
python tools/package_release.py
git add .
git diff --cached --stat
git commit -m "Prepare initial patch-only beta and player website"
git push -u origin main
```

The development checkout must remain outside this repository. `.gitignore` excludes common cartridge/save/build formats, and the distribution checker permits only the intended web, guide, packaging, and patch files. Review the staged file list before pushing.

## Optional GitHub Pages

If a separate site is requested later, set **Settings → Pages** to **GitHub Actions**, then run **Optional GitHub Pages (manual)** to deploy `docs`. It does not run automatically on a push.

The repository and README tutorial are sufficient for patch distribution without enabling Pages.

## Publish the patch release

In **Actions → Publish patch release → Run workflow**, choose `main`. This validates the patch, creates the ZIP, and uses the repository's temporary Actions token to create **v0.1.0-beta.1** as a prerelease. It attaches only the BPS, patch-and-guide ZIP, checksums, and manifest. Release notes come from `RELEASE_NOTES.md`. No personal access token needs to be added to repository files or secrets.

The workflow refuses to overwrite an existing release. Use a new manifest version and update the patcher/download references when preparing a future release.

## Preview and rebuild the website

The HTML is already generated; no build is required for Pages. For a local preview, serve `docs` with a static HTTP server. For example:

```text
python -m http.server 8765 --directory docs --bind 127.0.0.1
```

Then visit `http://127.0.0.1:8765/`. Use HTTP localhost or HTTPS for the browser patcher's cryptographic checks. A file-system `file:` preview may not permit the patch/manifest fetches.

After editing player Markdown, install `requirements.txt` and run `python tools/build_pages.py`, then repeat the distribution check. The release ZIP is generated under ignored `release-bundle/` and contains no ROM.
