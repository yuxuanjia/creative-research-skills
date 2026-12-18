---
name: app-screenshot-builder
description: "Compose a store graphic from an actual screen and a short headline. Use for app screenshot builder."
---

Use verified screens in the requested locale. Check the source for personal data and metadata before embedding. Match each headline to visible UI evidence. Arrange one promise per screen. Preserve aspect ratio and navigation controls.

Run the helper for each clean PNG, using the requested canvas dimensions. The SVG is a draft and includes the source bytes. Verify font support, line length and legibility at thumbnail size. Shorten the headline if the automatic fit becomes too small. Export PNGs when requested and inspect actual pixel dimensions. Do not publish or submit as part of layout work.

Supply your own redacted screen.png. The SVG embeds the entire PNG. Inspect typography, margins and dimensions before exporting a raster image.

    python3 scripts/layout.py screen.png "Remember the last price" 1320 2868 > preview.svg
