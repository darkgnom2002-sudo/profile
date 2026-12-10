# Nocturne Residence — Shikimori theme

The current editable modular source is included in `releases/nocturne-residence-v2-source.zip`.

## Release v2
- Profile layout is rebuilt from the inspected DOM order: history, brief, mobile actions, info.
- Uses the existing approved wallpaper and avatar already stored in `assets/background/residence-wallpaper.jpg` and `assets/avatar/profile-avatar.png`.
- CSS modules, build script, metadata JSON, validation JSON, and install-ready CSS bundle are in the release archive.
- Asset URLs in the install bundle point to this repository's `nocturne-rebuild` branch. Do not rename or move the asset files without rebuilding the bundle.

## Install
1. Download and extract the v2 source archive.
2. Keep the existing `assets/` directory from this repository beside the extracted project files.
3. Disable older Nocturne CSS on Shikimori.
4. Paste `dist/nocturne-residence.shikimori.css` into custom CSS.
5. Hard-refresh and verify desktop profile, anime list, manga list, and mobile layouts.

## Verification
Source JSON and CSS build checks pass. Live rendering on Shikimori has not yet been verified; see `validation/checklist.json`.
