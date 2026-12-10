# Nocturne Residence

A modular Shikimori profile theme for profile **642148**. The project keeps Shikimori's native document flow and styles existing profile components rather than replacing them with a fabricated layout.

## Structure
- `assets/background/residence-wallpaper.jpg` — hosted background asset.
- `assets/avatar/profile-avatar.png` — avatar source asset.
- `css/` — ordered theme modules.
- `dist/nocturne-residence.shikimori.css` — installable single-file stylesheet.
- `scripts/build.py` — deterministic bundle builder.
- `docs/` — selector map, build and test notes.

## Build
```bash
python3 scripts/build.py
```

## Install
1. Upload the avatar through Shikimori's normal profile settings.
2. Paste the contents of `dist/nocturne-residence.shikimori.css` into custom CSS.
3. Disable older Nocturne styles first.
4. Test desktop and mobile before treating the theme as finished.

## Important
The repository is source-first. A successful CSS parse does not prove a live Shikimori render. Layout changes are deliberately conservative until verified against the live DOM. No JavaScript injection is required for the current design.
