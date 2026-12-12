# Diagrams

Most diagrams in this repository are Mermaid blocks inside the lesson that needs them, so they version with the text and render in both GitHub themes.

This folder holds stand-alone SVG files only when Mermaid cannot express the drawing: rack elevations, cabling, storage layouts and anything with precise positioning.

Naming: `<module>-<lesson>-<short-name>.svg`, for example `09-17-bonding-modes.svg`.

Every SVG needs:

- `role="img"`, `<title>` and `<desc>`
- readable text at 16 px or larger
- colours that work on both light and dark backgrounds
- no embedded fonts, no external references, no raster images
