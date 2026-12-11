# Glyph library

The AI Staff HQ glyphs are small diagrams of the work. A bookmark identifies a stored transcript, a returning arrow marks the action to resume, and connected boxes show the Planning Swarm's coordinated steps. The specialist set gives each active role a distinct visual cue alongside its name.

[Open the full-size specimen sheet](assets/glyphs/glyph-sheet.svg) · [Get the reusable SVG sprite](assets/glyphs/glyph-sprite.svg)

![Thirty-two glyphs grouped by workbench, workflow, run status, and active specialists. Each glyph is described below.](assets/glyphs/glyph-sheet.svg)

## Choose by meaning

Use a workbench glyph for an entry point or object, a workflow glyph for a step or resource, and a status glyph for a reported run state. On a specialist card, pair the role glyph with its title. If an experimental or archived role has no dedicated artwork, use the generic Specialist glyph and print the full role name. The [roster configuration](../../config/specialist_roster.yaml) defines the active roles.

### Workbench

| Glyph | Use it for |
| --- | --- |
| [Specialist](assets/glyphs/specialist.svg) | An individual reusable AI role. |
| [Roster](assets/glyphs/roster.svg) | The specialist directory or the action to see available roles. |
| [Conversation](assets/glyphs/conversation.svg) | An interactive chat with a specialist. |
| [Resume](assets/glyphs/resume.svg) | An action to return to a saved conversation. |
| [Saved session](assets/glyphs/saved-session.svg) | A stored conversation or the list of stored conversations. |
| [One-shot](assets/glyphs/one-shot.svg) | The CLI option for asking one question without entering interactive chat. |
| [Terminal](assets/glyphs/terminal.svg) | Shell commands and the command-line entry point. |
| [Dashboard](assets/glyphs/dashboard.svg) | The optional local web interface. |

### Workflow

| Glyph | Use it for |
| --- | --- |
| [Planning Swarm](assets/glyphs/planning-swarm.svg) | A task distributed across specialists or a link to that workflow. |
| [Handoff](assets/glyphs/handoff.svg) | One step passing work to the next. Put the receiving step in the adjacent label when it is known. |
| [Review](assets/glyphs/review.svg) | Inspecting an output or the evidence behind it. |
| [Approval](assets/glyphs/approval.svg) | A decision gate that can allow a run to continue. Name the decision. |
| [Model provider](assets/glyphs/provider.svg) | The configured external model service. Name the service when it is known. |
| [Settings](assets/glyphs/settings.svg) | Configuration options, such as model routing or execution bounds. |
| [Reference](assets/glyphs/reference.svg) | Documentation, instructions, or a linked reference. |
| [Run log](assets/glyphs/run-log.svg) | A record of an execution or its step details. |

### Run status

| Glyph | Visible label | Foreground on off-black | Use it for |
| --- | --- | --- | --- |
| [Running](assets/glyphs/running.svg) | Running | `#A6ACCD` | Work currently in progress. A static glyph is sufficient. |
| [Completed](assets/glyphs/completed.svg) | Completed | `#98C379` | The runner reached completion. Review the output against the task's criteria. |
| [Blocked](assets/glyphs/blocked.svg) | Blocked | `#EBD2BE` | A prerequisite or approval needs attention. Include the reason and next available action. |
| [Failed](assets/glyphs/failed.svg) | Failed | `#E06C75` | A run ended in an error. State the cause when known and how to recover. |

Use the text status that corresponds to the reported state. In the terminal, print it as plain text so it survives piping, copying, and color-disabled output. SVGs belong in visual surfaces.

### Active specialists

| Glyph | Primary association |
| --- | --- |
| [Chief of Staff](assets/glyphs/chief-of-staff.svg) | Compass for priorities and coordination. |
| [Market Analyst](assets/glyphs/market-analyst.svg) | Lens over a trend for markets and competition. |
| [Creative Strategist](assets/glyphs/creative-strategist.svg) | Lamp for concepts and creative direction. |
| [Brand Builder](assets/glyphs/brand-builder.svg) | Faceted form for identity and expression. |
| [Data Analyst](assets/glyphs/data-analyst.svg) | Bar chart for interpreting supplied data. |
| [Academic Researcher](assets/glyphs/academic-researcher.svg) | Books for literature and evidence. |
| [Scenario Planner](assets/glyphs/scenario-planner.svg) | Forked arrows for options and consequences. |
| [Copywriter](assets/glyphs/copywriter.svg) | Pencil for drafting and revision. |
| [Software Architect](assets/glyphs/software-architect.svg) | Isometric block for system structure. |
| [Automation Specialist](assets/glyphs/automation-specialist.svg) | Loop and pulse for repeatable tasks. |
| [Productivity Architect](assets/glyphs/productivity-architect.svg) | Calendar for routines and workflows. |
| [Quality Control Specialist](assets/glyphs/quality-control-specialist.svg) | Checklist for review against criteria. |

## Size and alignment

- Draw on a 24 × 24 viewBox with a 2-unit outline, round caps, and round joins. Keep the outer stroke at least one unit inside the bounds. Center by visual weight. Favor simple silhouettes and recognizable internal gaps.
- Use 24 px in normal controls or lists and 32 px in feature cards and diagrams. Use 16–20 px for quiet inline context when the label is prominent and the stroke remains legible.
- Keep 8 px between a 24 px icon and its label. In a button or list row, align the icon to the label's optical center. For a wrapped label, align the icon to the first line. Aim for a 44 × 44 px or larger hit area on primary controls.
- Place a single glyph per label when possible. Keep the icon shape and proportions intact. Use the type system for labels and the identity mark for brand attribution.

## Color and accessible labels

On Candlelite off-black (`#121212`), standalone SVGs default to warm beige (`#EBD2BE`). Use lavender (`#A6ACCD`) for secondary or informational cues. Use the designated status colors with the visible status words. The four foreground colors have computed contrast ratios of 12.93:1 (beige), 8.39:1 (lavender), 9.29:1 (green), and 5.86:1 (red) against off-black. If an application uses a beige field, set the glyph to off-black and keep the status label explicit.

If the adjacent label carries the meaning, use `alt=""` on an image or `aria-hidden="true" focusable="false"` on an inline SVG. Give a meaningful standalone image concise alt text. Use visible text on primary controls. When space requires an icon-only control, give the button or link an accessible name that states the action, such as `aria-label="Resume saved session"`. Keep focus visible. Announce meaningful asynchronous state changes in text.

## Use the files

Individual SVGs work as image files. The sprite contains a `symbol` for each glyph. Each symbol uses `currentColor` and follows the pattern `hq-<filename stem>`. For example, `resume.svg` maps to `hq-resume`.

With the sprite served from the same origin, reference it from a labeled control as shown below. Replace the relative file path with the path for the consuming page.

```html
<button class="resume-button" type="button">
  <svg width="24" height="24" viewBox="0 0 24 24"
       aria-hidden="true" focusable="false">
    <use href="assets/glyphs/glyph-sprite.svg#hq-resume"></use>
  </svg>
  <span>Resume saved session</span>
</button>
```

For a self-contained file or an environment that restricts external sprite references, copy the relevant symbol into an inline SVG sprite and use `href="#hq-resume"`. To recolor a glyph, set the outer SVG's CSS `color` to the appropriate Candlelite token. In a standalone `<img>`, use the asset's beige artwork on an off-black surface.

When revising artwork, edit the corresponding standalone geometry and mirror it in the sprite and specimen. Keep the symbol IDs stable for consumers.
