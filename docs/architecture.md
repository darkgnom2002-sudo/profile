# Architecture

The theme is split into ordered CSS modules:
1. tokens
2. global canvas
3. navigation
4. profile header
5. history and statistics
6. profile content
7. controls
8. responsive overrides

The stylesheet deliberately avoids replacing Shikimori's profile layout grid. Changes to column order or dimensions must be based on a fresh DOM inspection and visual testing.
