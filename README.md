# Nocturne Residence — Shikimori theme

## Release v2
The v2 source and install bundle are published under `releases/`:
- `nocturne-residence-v2-source.tar.xz` — CSS modules, build script, theme metadata, DOM map, validation checklist, and documentation.
- `nocturne-residence-v2-dist.tar.xz` — ready-to-paste compiled stylesheet at `dist/nocturne-residence.shikimori.css`.

Extract both archives into the same project directory. Keep the existing `assets/` directory in this repository unchanged: the stylesheet references the approved wallpaper and avatar at:
- `assets/background/residence-wallpaper.jpg`
- `assets/avatar/profile-avatar.png`

The compiled stylesheet uses absolute raw GitHub URLs on the `nocturne-rebuild` branch. Do not rename or move those assets without rebuilding the bundle.

## Install
1. Download both release archives and extract them into the repository/project root.
2. Disable older Nocturne CSS on Shikimori to avoid cascading conflicts.
3. Paste `dist/nocturne-residence.shikimori.css` into custom CSS.
4. Hard-refresh and inspect the profile, anime list, manga list, and mobile layouts.

## Verification status
JSON parsing and CSS bundle checks pass. The profile grid is based on the supplied DOM snapshot. Live Shikimori rendering and list-route selector behavior have not yet been verified; see `validation/checklist.json`.
