# Visual identity

Use the [visual brand book](index.html) to see the system in context. This guide sets the production rules for AI Staff HQ materials.

## The return tab

The bracket holds the work. The folded tab turns back into it. Together they make a small, directional mark that can stand beside a practical message about resuming.

| Version | Use |
| --- | --- |
| [Primary horizontal](assets/marks/lockup-primary.svg) · [transparent PNG](assets/marks/lockup-primary.png) | Default on Candlelite ink. The tab is lavender and the name is beige. |
| [Stacked](assets/marks/lockup-stacked.svg) · [transparent PNG](assets/marks/lockup-stacked.png) | Centered cover or narrow column with enough vertical room. |
| [Mono paper](assets/marks/lockup-mono-paper.svg) | One-color mark on ink. |
| [Mono ink](assets/marks/lockup-mono-ink.svg) · [transparent PNG](assets/marks/lockup-mono-ink.png) | Paper fields, single-ink reproduction, and the printed one-sheet. |
| [Standalone symbol](assets/marks/symbol-primary.svg) · [paper](assets/marks/symbol-mono-paper.svg) · [ink](assets/marks/symbol-mono-ink.svg) | Use where the name is already evident. Pair with the name in accessible text. |
| [Avatar](assets/marks/avatar-512.png) · [SVG](assets/marks/avatar.svg) · [favicon SVG](assets/marks/favicon.svg) · [favicon ICO](assets/marks/favicon.ico) | Repository or channel avatar and browser tab. Use the opaque tile in mixed environments. |

Allow at least one quarter of the symbol’s visible width between the visible logo and any text, image edge, or border. The horizontal lockup works from 160 CSS px or 42 mm wide. Use the stacked lockup from 144 CSS px or 38 mm wide. Use the full symbol from 24 CSS px. The dedicated favicon is drawn into a filled tile with 16, 32, and 48 px ICO exports. Treat these sizes as starting points and check the mark at its actual display size.

Keep proportions, orientation, and color order. Set it on a solid field. Use an exported lockup instead of retyping the wordmark. The SVGs use outlined lettering and travel without fonts. In a link with no other text, give the link the name of its destination. Use empty alt text when adjacent text already names AI Staff HQ.

## Candlelite palette

| Token | Hex | RGB | Role | Contrast on ink |
| --- | --- | --- | --- | --- |
| Ink | `#121212` | 18 / 18 / 18 | Background and text on filled controls | — |
| Paper | `#EBD2BE` | 235 / 210 / 190 | Main text, headings, warnings | 12.93:1 |
| Tab | `#A6ACCD` | 166 / 172 / 205 | Secondary text, links, rules, focus and action fill | 8.39:1 |
| Success | `#98C379` | 152 / 195 / 121 | Confirmed positive result | 9.29:1 |
| Danger | `#E06C75` | 224 / 108 / 117 | Failed action, destructive action | 5.86:1 |

Use ink text on filled Paper, Tab, Success, or Danger backgrounds. Put Paper, Tab, Success, and Danger text and glyphs on ink. The paper print treatment uses ink for all text and rules. Use an explicit state label with every semantic color. [Design tokens](assets/tokens.json) mirror the project’s [Candlelite theme](../../ui/theme.py).

Ratios refer to solid sRGB pairs. Artwork may contain natural photographic shading. Layout fields, UI elements, charts, and type use the five named colors. A commercial printer should proof from the supplied sRGB masters against the target stock and profile.

## Type

| Role | Family | Web starting point | Print starting point |
| --- | --- | --- | --- |
| Display | Fraunces 650 | 48–88 px at 1.02 for hero. 32–44 px at 1.1 for section titles. | 27–40 pt at 1.1 |
| Reading and controls | Atkinson Hyperlegible Next 400/700 | 18 px at 1.55 for reading. 16–18 px and 700 for labels. | 11–13 pt at 1.35 |
| Code and short metadata | IBM Plex Mono 400 | 15–16 px at 1.55. Keep labels short. | 10–11 pt at 1.35 |

Use sentence case and left alignment. Let body text run to about 60–70 characters on wider screens and reflow naturally on narrow ones. Use system serif, system sans, and system mono respectively if the brand fonts are unavailable. Terminal and user font settings take precedence. Bundled web specimens include local Latin fonts and their licenses. Use full upstream fonts for languages that exceed the subsets. [Fraunces](https://github.com/undercasetype/Fraunces), [Atkinson Hyperlegible Next](https://www.brailleinstitute.org/freefont/), [IBM Plex Mono](https://github.com/IBM/plex).

## Layout and imagery

- Use an 8 px base for layouts with 4 px steps for tight alignment. Use 24–32 px between related blocks and 48–64 px before a new section. On narrow layouts, use 16–24 px side gutters and one main column.
- Lead with one claim and one next action. Keep commands and status labels visible next to the thing they describe.
- Use one-pixel rules to indicate a real boundary or grouping. Reserve the thicker lavender rule for a selected step or a meaningful handoff. Square edges and clear gutters carry the system across product and campaign surfaces.
- Use [The working folio](assets/art/mood-folios.png) for the main campaign. Borrow the blank paper, open fold, close crops, and one distinctive tab. Use [The instrument drawer](assets/art/mood-trays.png) for explaining roles, steps, and handoffs. Borrow its even compartments, repetition, and one visible change.
- The [return pattern](assets/art/return-pattern.svg) works as a cover crop or a simple section divider. Keep the mark and content text outside it.
- Place headlines beside photography on an ink field. Crop around the fold or tab and keep each image readable at thumbnail scale. Use a sanitized real capture with a caption to show a current interface. Use a labeled specimen to explain proposed styling.
- Keep the illustration language tactile and practical. Use real objects and clear silhouettes. Skip mascot faces, stock circuitry, decorative glow, and synthetic screenshots.

The two [art masters and exports](README.md#asset-library) were produced with built-in ImageGen. [Production notes](source/IMAGE-PROMPTS.md) preserve the prompts. The vector logo, glyphs, and motif are original editable assets. Use the [glyph guide](06-glyphs.md) for icon labels and sizes, and the [product surface guide](07-product.md) for controls, terminal output, and documentation.
