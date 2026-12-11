# Product, terminal, and documentation style

This guide applies to future product changes and public captures. The [component specimens](index.html#product) show the proposed treatment. Current behavior and labels come from the [CLI](../../tools/activate.py), [dashboard](../../ui/app.py), and [operator docs](../../GETTING-STARTED.md).

## Task patterns

| Pattern | Put first | Preserve |
| --- | --- | --- |
| Start | A recognizable need and a specialist who can help | An exact specialist slug and a copyable command. Accept ordinary words or dictation for the task. |
| Resume | The specialist, which conversation will resume, and the action | The real selector and save behavior. Say “latest” only where the command selects the latest saved conversation. |
| Plan | The brief and the result the operator wants | The provider disclosure, run status, and review step. Use the specialist list or task dependencies only where they explain an actual plan. |
| Save | Where to find the record and how to return | Differentiate saved conversation text from recent model context. Say “Saved” after successful persistence. |
| Recover | What happened and a next action | Whether work was saved, preserved in memory, or unavailable, when known. Use explicit outcomes for failed, blocked, and completed runs. |

## Components

- **Actions.** Use a filled Tab button with Ink text for the next action. Use an outlined Tab button for a second action. Start labels with a verb such as “Start a conversation” or “Resume latest.” Group controls in reading order and make the action label visible.
- **Focus and reflow.** Use a 2 px visible focus outline with 3 px offset on dark backgrounds, with Tab or Paper chosen against the actual adjacent color. Keep controls at least 44 CSS px high when practical. Let labels wrap and keep the command usable on narrow screens. Preserve browser and terminal zoom.
- **Links.** Underline inline links. Give the destination a descriptive label. A text link can be quieter than a second button when it leads to reference material.
- **Fields.** Put visible labels above fields and place help and error copy next to the control. Make editable fields and their focus easy to find. Include options that can be spoken without reading punctuation. Keep placeholder text for examples.
- **Panels.** Use ink and a lavender rule or border. Use headings tied to the action inside. Reserve graphic treatments for the marketing frame so the work itself stays legible.
- **Status.** Include words with the color or icon. Use beige for “Warning,” lavender for “Running” and general information, green for a confirmed success, and red for failure. Report the specific action that finished. Keep any required recovery step adjacent. On the web, announce new non-urgent updates politely and use an alert for an error that requires immediate attention.
- **Progress.** Prefer text such as “Planning tasks” or “Waiting for model response” when the state is known. Keep results and status in the normal reading order. Prefer static diagrams or user-triggered movement. Honor reduced-motion settings where movement is used.
- **Icons.** Use the [glyph library](06-glyphs.md) beside clear text. Role shapes identify the task a specialist helps with. Semantic colors belong to state.

## Terminal

Use [the shared Rich theme](../../ui/theme.py). Put commands and paths in monospaced text and give them enough room. Keep prompts concise and put results, saved locations, and recovery steps in text that survives plain output. A style should never carry the sole meaning of a state.

Use one copyable command per block. Include the working directory or setup prerequisite where needed. Keep the shell prompt, model output, and commentary out of command blocks intended for copying. Preserve exact flags and exit behavior. When recording, use a clean shell and a fictional task. Crop account names, home paths, transcripts, keys, and environment settings. Caption important terminal text and put the commands in the accompanying description.

## Documentation and acceptance

Use need-based headings such as “Start or resume” and “Find a specialist.” Start procedures with the intended outcome, keep one action per step, and say what indicates it worked. For status and privacy language, follow [verbal identity](04-voice.md).

Before approving a new product surface, use actual keyboard navigation, 200% zoom and narrow reflow, a light and a dark host, a screen reader, and a no-color terminal. Confirm logical focus, clear state labels, announced errors, copyable commands, and legibility. Match each claimed product state to a corresponding functional check. The static specimens support review of the design and vocabulary.
