# AI-Staff-HQ agent guide

This is the canonical project instruction file for all coding assistants.

## Operating contract

- Lead with the outcome or next action. Distinguish current evidence, inference,
  stale information, and unknowns. Keep progress and verification reports concise.
- Ryan uses aliases, short codes, text expansion, and voice input. Minimize typing,
  repeated setup, and repeated explanation. Interpret likely dictation errors in
  context; when judgment is needed, ask one concise lettered question at a time
  and accept a letter or a brief custom answer.
- Treat this as a production-quality personal tool: local, single-user, and built
  to preserve intention, useful work, decisions, and an easy return point. Reliable
  saves, clear errors, interruption recovery, backup/export, and straightforward
  startup/shutdown matter more than adding features.
- Keep speculative accounts, billing, hosted infrastructure, and multi-user
  machinery out of the default scope. Additional services and dependencies must
  earn their upkeep through a concrete personal benefit. Preserve existing useful
  capabilities; this policy does not authorize feature removal or data changes.
- Preserve unrelated working-tree changes. Do not stage, commit, push, deploy, or
  publish unless Ryan explicitly delegates that exact action. For cross-system
  work, read `/Users/ryanjohnson/Projects/cyborg/MANUAL.md`: human-authored sections
  own policy; its generated appendix is observed state. Its exact
  `cyborg auto --build` exception applies only to that workflow after announcing
  its documented internal commits, never to unrelated commits or publication.
- Use targeted checks for the changed behavior. Run deterministic gates quietly
  and report failures and concise outcomes. Give Ryan a copyable command for full
  suites, GitNexus indexing, and other long-running checks instead of running them.
  Do not launch browser verification without his authorization.
- Keep API credentials private and provider calls deliberate and bounded. Local
  execution can use chosen external APIs; it does not mean requests stay offline.

## Working map

| Area | Source |
| --- | --- |
| Specialist definitions and active/experimental selection | `staff/`, `config/specialist_roster.yaml` |
| Specialist loading, prompts, model routing, conversation state | `tools/engine/` |
| Interactive and one-shot CLI | `tools/activate.py` |
| Graph and swarm execution | `orchestrator/`, `workflows/` |
| Optional Streamlit dashboard | `ui/app.py` |
| Focused checks and planning fixtures | `tests/`, `evals/` |

Start with a single specialist when it can do the job. Use orchestration when
independent work, dependencies, or a distinct review step justify the extra calls.
Keep reference material discoverable without loading every document into every run.

## Implementation and verification

- Follow existing patterns; use type hints and Pydantic for configuration and data
  models. Validate untrusted inputs at their boundary. Report actionable errors;
  do not silently suppress failures or describe partial output as successful work.
- Add focused tests for new behavior and regressions. A passing local fixture or
  unit test establishes only its tested contract, not live-provider, browser,
  assistive-technology, or human acceptance.
- Use `ModelRouter.create_llm` for model clients so configured timeouts, retries,
  and OpenRouter fallback settings remain centralized. See `MODEL_CONTROL.md`
  and `.env.example` before changing routing. Verify model IDs against
  `https://openrouter.ai/api/v1/models` before putting them in config or docs.
- Tool-using specialists use `langchain.agents.create_agent`. Use LangGraph for
  multi-agent workflows and import specialist constants from
  `workflows/constants.py`. Add dashboard access when the workflow benefits from it.
- Create specialists from an existing YAML definition or the YAML block in
  `templates/persona/new-staff-member-template.md`; renaming the entire Markdown
  document does not produce valid YAML. Validate only the changed definition:
  `uv run tools/validate_specialist.py staff/<department>/<slug>.yaml`.
  Review `config/specialist_roster.yaml` separately before changing the active team.
- Update the relevant operator documentation when behavior changes. Keep model
  details in `MODEL_CONTROL.md` and common setup in `GETTING-STARTED.md` rather
  than copying them into every assistant guide.

## Candlelite theme

All user-facing web, CLI, and visual UI must use only this palette:

| Use | Color |
| --- | --- |
| Background | `#121212` |
| Primary text, warnings | `#EBD2BE` |
| Accents, borders, muted/informational text | `#A6ACCD` |
| Success/positive | `#98C379` |
| Danger/negative | `#E06C75` |

Default to beige text on the off-black background. Do not introduce other colors,
RGBA/HSLA, alpha hex colors, gradients, or shadows that add non-palette tones.
Use shared semantic styles and CSS variables at `:root`; keep inline styling to a
minimum. Map Rich styles to the same palette. Preserve contrast, visible focus,
and usable controls; check both light and dark host environments when UI
verification is authorized.

```css
:root {
  --bg-color: #121212;
  --text-color: #EBD2BE;
  --accent-primary: #A6ACCD;
  --accent-success: #98C379;
  --accent-danger: #E06C75;
  --card-bg: var(--bg-color);
  --border-color: var(--accent-primary);
}
```

## Reference

- `README.md`: purpose, everyday commands, and persistence contract.
- `GETTING-STARTED.md`: first setup, resume, optional UI, and specialist creation.
- `docs/QUICK-REFERENCE.md`: specialist directory.
- `docs/phase4.md`: orchestration entrypoints.
- `docs/planning_swarm_evals.md`: deterministic fixtures and live capture.

<!-- gitnexus:start -->
# GitNexus — Code Intelligence

This project is indexed by GitNexus as **AI-Staff-HQ** (2322 symbols, 3817 relationships, 134 execution flows).

> Index stale? Run `node .gitnexus/run.cjs analyze --index-only` from the project root — it auto-selects an available runner. No `.gitnexus/run.cjs` yet? Bootstrap with `npx`, `bunx`, or `pnpm dlx` — e.g. `bunx gitnexus@latest analyze` (npm 11 npx crash; #1939).

## Always Do

- **MUST run impact before editing.** Use `impact({target: "symbolName", direction: "upstream"})` or `node .gitnexus/run.cjs impact "symbolName" --direction upstream --repo .`; report callers, processes, and risk. Never substitute grep for graph analysis.
- **MUST analyze graph changes before committing.** Use `detect_changes({scope: "all"})` (MCP) or `node .gitnexus/run.cjs detect-changes --scope all --repo .` (CLI fallback). `partial: true` or `truncated: true` is not a clean check — a zero means unseen, not unaffected; re-run it. For regression review: `detect_changes({scope: "compare", base_ref: "main"})` or `node .gitnexus/run.cjs detect-changes --scope compare --base-ref "main" --repo .`.
- MUST warn on HIGH/CRITICAL `risk` pre-edit; never use `riskSharedAxes` to waive a HIGH/CRITICAL `risk` warning. Compare File/symbol: MCP File omits axes; Graph-RAG expands File.
- **MUST treat `risk: UNKNOWN` as unresolved, not as low.** An empty caller set is not evidence the symbol is unused — it can also mean the callers are not resolvable by the index (plain-object property access, dynamic dispatch, cross-language calls). `impact` pairs `UNKNOWN` with a `riskNote` saying so. Confirm with a text search before treating the symbol as safe to change or delete; do not proceed on the strength of a zero.
- **MUST use `query({search_query: "concept"})` for concepts/flows, `context({name: "symbolName"})` for a named symbol, or `impact` for blast radius, on read-only callers, dependencies, imports, or execution flow.** Graph first; text search only for empty/`UNKNOWN`/literals.
- For security review, `explain({target: "fileOrSymbol"})` lists taint findings (source→sink flows; needs `analyze --pdg`).

## Never Do

- NEVER edit a function, class, or method before MCP/CLI impact analysis.
- NEVER ignore HIGH or CRITICAL risk warnings from impact analysis, and never read `UNKNOWN` as an all-clear — it means the walk could not answer, which is the one verdict that requires confirming by other means.
- NEVER rename symbols with find-and-replace — use `rename` which understands the call graph.
- NEVER commit before MCP/CLI graph change analysis.

## Resources

| Resource | Use for |
| --- | --- |
| `gitnexus://repo/AI-Staff-HQ/context` | Codebase overview, check index freshness |
| `gitnexus://repo/AI-Staff-HQ/clusters` | All functional areas |
| `gitnexus://repo/AI-Staff-HQ/processes` | All execution flows |
| `gitnexus://repo/AI-Staff-HQ/process/{name}` | Step-by-step execution trace |

## CLI

| Task | Read this skill file |
| --- | --- |
| Understand architecture / "How does X work?" | `.claude/skills/gitnexus-exploring/SKILL.md` |
| Blast radius / "What breaks if I change X?" | `.claude/skills/gitnexus-impact-analysis/SKILL.md` |
| Trace bugs / "Why is X failing?" | `.claude/skills/gitnexus-debugging/SKILL.md` |
| Rename / extract / split / refactor | `.claude/skills/gitnexus-refactoring/SKILL.md` |
| Tools, resources, schema reference | `.claude/skills/gitnexus-guide/SKILL.md` |
| Index, status, clean, wiki CLI commands | `.claude/skills/gitnexus-cli/SKILL.md` |

<!-- gitnexus:end -->
