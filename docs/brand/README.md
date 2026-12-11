# AI Staff HQ brand and marketing kit

[Open the visual brand book](index.html) · [Preview the launch page](launch.html)

**Position:** A local toolkit for reusable AI specialists.  
**Campaign line:** Give the work a place to come back to.  
**First audience:** Solo makers comfortable in a terminal, especially people returning to writing, research, or software planning across several sessions.

This is a working identity and launch package for owner review, dated November 12, 2026. The positioning keeps AI Staff HQ grounded in the existing single-user project. The core example uses one specialist and one saved conversation. Python, `uv`, and a configured model provider are part of the documented setup. Model requests go to that provider.

## Guides

| Guide | Use it to |
| --- | --- |
| [Brand strategy](01-strategy.md) | Choose the category, audience, promise, proof, and first-use story. |
| [Market and SWOT](02-swot.md) | Review the current alternatives and prioritize the next evidence to collect. |
| [Visual identity](03-visual.md) | Use the logo, color, typography, layout, and imagery consistently. |
| [Verbal identity](04-voice.md) | Write product descriptions, directions, and recovery messages. |
| [Marketing and launch](05-marketing.md) | Adapt landing, repository, article, email, and social copy. Prepare the captioned demo and evaluate the first rollout. |
| [Glyph library](06-glyphs.md) | Choose a meaningful product or specialist glyph and use it accessibly. |
| [Product surfaces](07-product.md) | Design future controls, status messages, terminal output, and documentation. |

## Asset library

| Asset | Use and format |
| --- | --- |
| [Logo and mark exports](assets/marks/) | Outlined SVG horizontal and stacked lockups, mono variations, symbols, transparent PNGs, 512 px avatar, and favicon. |
| [The working folio](assets/art/mood-folios.png) · [The instrument drawer](assets/art/mood-trays.png) | Annotated 1440 × 1000 PNG mood boards for campaign and product explanation. |
| [Folios master](assets/art/folios-master.png) · [WebP](assets/art/folios.webp) | 1536 × 1024 original and web-ready campaign image. |
| [Trays master](assets/art/trays-master.png) · [WebP](assets/art/trays.webp) | 1536 × 1024 original and web-ready supporting image. |
| [Return pattern](assets/art/return-pattern.svg) | Editable vector motif for covers, dividers, or large supporting fields. |
| [Glyph sheet](assets/glyphs/glyph-sheet.svg) · [sprite](assets/glyphs/glyph-sprite.svg) · [individual SVGs](assets/glyphs/) | 32 glyphs for the workbench, workflow, feedback, and 12 active specialists. |
| [Share card](assets/campaign/social-preview.png) · [square](assets/campaign/social-square.png) · [portrait](assets/campaign/social-portrait.png) | 1200 × 630, 1080 × 1080, and 1080 × 1350 PNGs with safe text areas. Use the captions in the launch kit. |
| [Demo opener](assets/campaign/demo-title.png) | 1920 × 1080 PNG for the start-and-resume walkthrough. |
| [Copywriter demo](launch.html#demo) | Silent MP4 replay, readable transcript, and captured CLI excerpts from a real start, pause, and resume. |
| [Planning Swarm demo](launch.html#planning-swarm-demo) · [walkthrough](planning-swarm.html) · [final plan](planning-swarm.html#plan) | Silent MP4 replay of the live rerun, reviews, and final editing pass under the original 200-word limit. |
| [Illustrated workflow](assets/campaign/illustrated-workflow.png) | 1600 × 900 PNG explaining start, pause, and resume with Copywriter. |
| [Product one-sheet](one-sheet.pdf) | US Letter handout with selectable text and a linked project reference. Use the [HTML overview](launch.html) when a web reading format is preferable. |
| [Design tokens](assets/tokens.json) · [CSS](assets/brand.css) · [local fonts and licenses](assets/fonts/) | Editable shared design values and files used by the HTML specimens. |

## Editing and reuse

- Edit the Markdown and HTML directly. The HTML pages open locally and have no scripts or remote font dependencies. Keep the assets folder beside them.
- Edit vector artwork as SVG. Keep the palette, proportions, clear space, and labels. Use a transparent PNG export when the destination needs a raster file.
- [Campaign source](source/build_campaign.py) regenerates the campaign PNGs and both boards with Pillow and FreeType with WOFF2 support. From the repository root, run `python3 docs/brand/source/build_campaign.py` in that environment.
- [One-sheet source](source/build_one_sheet.py) regenerates the PDF with ReportLab, Pillow, and the assets beside it. Run `python3 docs/brand/source/build_one_sheet.py` in that environment. The PDF uses available print serif and sans fonts with IBM Plex Mono. The handout is untagged.
- [Copywriter demo source](source/build_copywriter_demo.py) renders the MP4 from the [captured exchange](assets/demo/copywriter-session.json) with Pillow and FFmpeg. Run `python3 docs/brand/source/build_copywriter_demo.py` in that environment.
- [Planning Swarm demo source](source/build_planning_swarm_demo.py) renders the MP4 and poster from the [captured run](assets/demo/planning-swarm-run.json) with Pillow and FFmpeg. Run `python3 docs/brand/source/build_planning_swarm_demo.py` in that environment.
- [Art prompts](source/IMAGE-PROMPTS.md) record how the two generated still lifes were made. The fonts retain their bundled SIL Open Font License notices. Project and brand reuse terms remain an owner decision.

## First release decision

Review the [SWOT priorities](02-swot.md#priority-actions) and the [captured CLI walkthrough](launch.html#demo) before a public rollout. Confirm the destination, name use, license, and support terms for the intended release. The public audience and message are working choices.
