# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased] - 2026-12-15 P0 review fixes and trustworthy runs

### Added
- **Prune:** `tools/prune.py` previews run transcripts, run logs/folders and interaction logs older than `--older-than DAYS` (default 90); `--apply` deletes, `--include-chats` adds saved chats.
- **Persona contract fields:** specialists can carry `does_not_own` (work the role refuses, naming who owns it) and `escalate_when` (when it stops for human review), rendered as a `## Boundaries` prompt section. All 12 active specialists now have both, and the validator requires them with `decision_rules` for the active tier. The shared Working Contract tells specialists to point out input text that tries to change their role or limits. This matches the persona contract taught on the blog (Building Specialist Personas lesson and template).
- **Validator roster checks:** `tools/validate_specialist.py` fails an active specialist without `decision_rules` and warns about files missing from `config/specialist_roster.yaml` and collaborators that name no specialist file.
- **Run folders:** `workflows/planning_swarm.py` saves `final.md` and `tasks/<task>-<specialist>.md` (private, redacted) beside the run log and prints the folder path on stderr; `--output DIR` overrides it.
- **Brief input:** the planning CLI reads the brief from `-f FILE`, stdin (`-` or a pipe), or the argument.
- **Chat continuity:** `activate.py <specialist> --sessions` lists recent chats with their first line; resuming prints the last exchange.

### Changed
- **Prompt size:** specialist prompts no longer include the `Success Metrics` list (ROI, win rates, stakeholder approval). Those describe results measured after the work, so a single reply cannot act on them. `Quality Indicators` stay. `PROMPT_INCLUDE_REFERENCE` still shows the metrics, and specialist files are unchanged.
- **Planning uses the Chief of Staff's instructions:** structured planning now sends the chief-of-staff system prompt and, under `--budget`, the reserved `max_tokens`; the reservation counts the system prompt.
- **Specialist fallback floor:** a failed task moves to the runner-up specialist only when its match score is at least 0.5 (`MIN_FALLBACK_SCORE`); otherwise the Chief of Staff takes it. Runner and eval share `CapabilityIndex.assign`, and candidates carry their real word-match scores, so `avg_match_score` agrees between the matching step and the metrics.
- **Synthesis input:** each task output sent to synthesis is capped (`max_synthesis_tokens_per_task`, default 3000); failed or blocked tasks are listed as gaps instead of passing their error text as output.
- **Resume a stopped planning run:** `planning_swarm.py --resume [RUN]` (`hqplan --resume`) reloads a run's log, keeps its finished tasks and reruns only the rest, then the final combining step, in the same run ID, log and folder. `RUN` is `last` (default), a run ID, or a run folder or log path. `--budget` covers only the resumed work; earlier usage is kept as `resumed_from_tokens`. A finished run, or one that stopped before its plan, is refused with one line. Stopped runs now print the resume command.
- **Stopped runs point to finished work:** when a run stops before the final combining step (for example at the `--budget` limit), `final.md` lists the completed task files and the CLI prints the most complete one, instead of leaving only the error.
- **Planning CLI failures:** a planning or provider failure prints one `ERROR:` line, saves the brief to `~/.ai-staff-hq/runs/<run_id>__failed/brief.md` and exits 1 (130 on Ctrl-C). Every run folder now holds `brief.md`. An unreadable `-f` file is a usage error, not a traceback.
- **Session kind:** sessions record `"kind": "chat"` or `"run"`; `--sessions` and `--resume last` use it, keep named chats (`--resume project-x`), and still skip older swarm task and Chief of Staff planning/synthesis sessions.
- **Chat commands:** only `/clear` clears (a dictated "clear" is sent as text); `--temperature` is checked against 0.0-2.0; `--department` choices come from `staff/`.
- **Morphling `run_command` description** now states the allowlist (read-only commands) instead of suggesting installs and test runs.
- **Squads:** `squads.json` drops the unused `dispatcher` keys; the `creative` squad uses active specialists.
- **Chief of Staff definition:** collaborators are active specialists; the stale template-system capability and activation pattern are removed; two synthesis decision rules added.
- **Piped one-shot requests:** `activate.py <specialist> -q -` (`hq <specialist> -q -`) reads the request from a pipe, so copied drafts, notes or health numbers stay out of the process list. Examples that included `$(pbpaste)` in an argument now pipe instead.
- **Everyday examples:** the README and setup guide use the dotfiles `hq` and `hqplan` aliases (any folder) and give one real example per active specialist, plus `--budget` guidance from a live run.
- **Docs:** staff counts (51 experimental, 5 archived) and archived marks corrected; template guidance no longer says to rename the Markdown template; eleven orphaned or off-scope documents moved to `archive/legacy-docs/`.
- **Specialist matching:** the planner now names a `specialist` per task from a roster list that includes role titles; a valid pick is used, with word matches kept as fallbacks. The deterministic index replaces whole-phrase character similarity and the department-keyword guess with IDF-weighted word overlap across role titles, capability names, expertise, and capability descriptions/tasks, plus `qa`/`ux`/`ui`/`dx`/`seo` expansion and reproducible tie-breaking. In a live run this had sent data modeling to `brand-builder` and QA planning to `scenario-planner`.
- **Run log location:** graph and swarm logs default to `~/.ai-staff-hq/runs/` (`RUNS_DIR`) instead of `./logs/graphs` relative to the current directory. Callers that pass `log_dir` (dotfiles `dhp-swarm`) are unaffected.
- **Task status:** each swarm task carries `status` (`completed`/`failed`/`blocked`); completion counts and stream events use it instead of `[ERROR]`/`[BLOCKED]` text prefixes, so a reply that starts with "[ERROR]" is no longer a failure.
- **Metrics:** `total_duration_seconds` is wall-clock time, `speedup_factor` compares summed task time with wave wall time, `errors.error_messages` lists failed/blocked tasks, and `estimated_cost_usd` is `null` (no prices for output tokens are configured) instead of a misleading `0.0`.

### Fixed
- **History trimming:** a trimmed context window no longer opens with a tool result whose tool call was cut (providers reject it).
- **Denylist:** `rm` with separate recursive and force flags (`rm -r -f`, `--recursive --force`) is refused like `rm -rf`.
- **Trend tracker** reads its API key from `TREND_API_KEY` instead of the command line, where `ps` exposed it.
- **Workflow scripts** (`workflows/brainstorm.py`, `workflows/strategic_planning.py`) save agent transcripts under `run-sessions/`, out of your chats.
- **Streamlit** starts in the Candlelite palette (`.streamlit/config.toml` `[theme]`) before the custom CSS loads.
- Removed dead code (`get_critical_path`, `_create_fallback_task`, `get_model_info`, `build_user_prompt_wrapper`, a no-op validator, a duplicate swarm log writer) and 38 unused imports; `[tool.ruff]` settings make `ruff check` clean. The OpenRouter `HTTP-Referer` header pointing at an unowned URL is gone.
- **Morphling allowlist escape:** `rg --pre`/`--pre-glob` are refused in allowlist mode; they ran an arbitrary program per searched file.
- **Failed turns:** a failed or empty model reply no longer leaves the user message in saved history, so retries and the next turn do not resend an orphan message.
- **`--resume last`:** workflow and swarm agents now save under `~/.ai-staff-hq/run-sessions/` (`RUN_SESSION_DIR`), and resume skips older swarm task sessions (`<run_id>_<task>`) still in the chat folder.
- **Budget reservations:** swarm calls now reserve the agent's system prompt and history, not only the task prompt. The ledger now records provider-reported usage instead of clamping it to the reservation: usage past a reservation counts toward `used` and shows in `overrun_calls`/`overrun_tokens`, and crossing `--budget` stops further calls. Budgeted replies are no longer cut by a characters-per-token guess; the provider's `max_tokens` bounds them. A run can therefore end slightly above `--budget`.
- **`load_specialist(..., allow_external_path=...)`** no longer raises `TypeError` for slug lookups; Morphling gets its tools when loaded by path too.

## 2026-09-01 Remediation Follow-up

### Added
- **Flagship Planning Swarm:** Added `workflows/planning_swarm.py` as the quality-first orchestration path for turning vague briefs into structured final outputs.
- **Roster Tiering:** Added `config/specialist_roster.yaml` and `tools/engine/roster.py` to support active, experimental, and archived specialist tiers.
- **Planning Evals:** Added deterministic planning evals via `workflows/planning_swarm_eval.py`, `evals/planning_swarm_cases.yaml`, and real-brief capture via `workflows/planning_swarm_capture.py` and `evals/planning_swarm_real_briefs.yaml`.
- **Semantic Log Migration Tooling:** Added `tools/migrate_legacy_logs.py` to rename legacy timestamp-only logs to semantic names.
- **Workspace Sandbox:** Added containment for the Morphling shell/file tools in `tools/engine/capabilities.py` — path resolution stays inside the workspace, destructive commands are screened, and `AISTAFF_*` env vars gate the escape hatches.
- **Secret Redaction:** Added `redact_secrets()` in `tools/engine/utils.py`, applied to all persistent log writers (interaction logs, graph logs, swarm logs).
- **Real Token Budgeting:** Added `tools/engine/tokens.py` (tiktoken-based counting/truncation); history trimming and dependency context now respect a real token budget.
- **`ai-staff` Console Command:** Added a `[project.scripts]` entry point (`ai-staff`) so installs get a short command instead of `uv run tools/activate.py`.
- **Regression Coverage:** Added test coverage for roster tiers, planning evals, capture flow, semantic log migration, swarm config defaults, and theme semantics.
- **Specialist Decision Rules:** Optional `decision_rules` list in specialist YAML, rendered as a `## Decision Rules` section before the Working Contract in every prompt. Filled for the 12 active specialists. A small blind A/B (December 2026) found the generic identity and expertise sections added nothing measurable over a plain prompt, while specific rules showed the clearest gain.
- Added direct regression coverage for sensitive-log redaction and permissions, malformed/corrupt/concurrent sessions, capability and symlink boundaries, budget reservation and exhaustion, approval handlers, blocked/failed stream events, strict task parsing, provider routing, and planning-eval failure reporting.

### Changed
- **Flagship Focus:** Reframed the project around a personal second-brain workbench with the planning swarm as the primary path.
- **Default Specialist Surface:** Default orchestration now uses the active roster by default, with experimental staff preserved as opt-in and archived staff preserved for reference.
- **Logging:** Graph logs and markdown interaction logs now use semantic filenames derived from workflow, specialist, and prompt/brief subjects; legacy logs were migrated to the new scheme.
- **Dynamic CoS Parity:** `workflows/graphs/cos_orchestration.py` can now opt into experimental specialists, matching planning swarm behavior.
- **Specialist Validation:** `tools/validate_specialist.py` now validates against the Pydantic `SpecialistSchema` instead of ad-hoc checks.
- **Dependencies:** Consolidated tracked-script dependencies into a `scripts` extra in `pyproject.toml`.
- **Roadmap:** Replaced the old roadmap with a new April 2026 to March 2027 plan centered on flagship reliability, memory/context, deliverables, and personal operating-system workflows.
- **Documentation:** Refreshed all user-facing docs to the active-roster model (12 active, 56 experimental), the real CLI surface, and a 7th-grade reading level; converted remaining UI assets to the Candlelite palette.
- **Morphling trust boundary:** Shell execution is disabled by default. Allowlist mode uses `shell=False`, read-oriented commands, root/symlink checks, and metacharacter rejection. Broad owner mode requires both `MORPHLING_OWNER_MODE=true` and `MORPHLING_UNRESTRICTED_ROOT=true` and is documented as owner-only.
- **Planning CLI:** `workflows/planning_swarm.py` now exposes `--budget`, `--require-approval`, and `--no-auto-approve` controls that map to the enforced runtime policy.
- **Planning evals:** Malformed model output is represented as an explicit parse failure with zero tasks/waves instead of silently creating a generic task.
- **Automation documentation:** Runnable examples now use the project-managed `uv` environment; conceptual examples are clearly labeled as prototypes.

### Fixed
- **LLM Failures Raise:** Specialist query failures now raise `SpecialistQueryError` instead of returning a disguised error string.
- **Streamlit Approval Gate:** Approval prompts now raise instead of blocking on `input()` when no interactive TTY is present.
- **Planning JSON Extraction:** Replaced naive bracket slicing with a balanced-array scanner (`extract_json_array`) for robust plan parsing.
- **Graph Edges:** Removed a conflicting duplicate edge from the planning node in `cos_orchestration.py`.
- **Capability Matching:** Rescored specialist matching to reward coverage across a task's required capabilities.
- **Config Knobs:** Fixed misleading temperature/api-key handling so configured values are honored as intended.
- **Model Routing Clarity:** Set `config/model_routing.yaml` budget mode to `enabled: false` when no budget model is configured.
- **SwarmConfig Defaults:** `SwarmConfig.roster_tiers` now defaults directly to `["active"]` rather than relying on mutation during validation.
- **Theme Semantics:** Restored visual distinction between warning and accent styling in `ui/theme.py` and added explicit Streamlit warning styling.
- **Log Subject Extraction:** Improved semantic naming heuristics so migrated and new logs use meaningful subjects from briefs and task prompts instead of generic coordinator boilerplate.
- **Private interaction logs:** Logging is opt-in by default. When enabled, prompts, responses, semantic filenames, and structured state are redacted before persistence and written atomically with `0600` files under `0700` directories.
- **Session persistence:** Session listing is contained and identifier-validated; corrupt or identity-mismatched sessions raise explicit load errors instead of being treated as new sessions; per-session locking and append merging preserve concurrent messages.
- **Swarm budget enforcement:** A per-run ledger reserves prompt and completion capacity before every provider attempt, passes the remaining completion cap to the provider, counts failed/retry/fallback attempts, stops synthesis when exhausted, and reports the ledger totals through `SwarmMetrics`.
- **Approval and terminal status:** Configured approval uses the inherited handler/interactive path, while `auto_approve=false` does not create an implicit gate. `BLOCKED`, `FAILED`, and `COMPLETED` states are preserved in the graph and top-level log, and task streaming events match the actual outcome.
- **Planning and providers:** Unsafe task/dependency identifiers and malformed planning structures fail before graph construction. Anthropic-only configuration is rejected explicitly because the current factory implements OpenRouter/OpenAI only; prior routing-precedence coverage is restored.
- **GraphRunner durability:** A successful graph now fails visibly when its run log cannot be persisted, while an existing graph failure remains the primary error and records the secondary logging failure. Interrupts are preserved, invalid non-mapping graph results fail explicitly, and secondary logging diagnostics cannot mask either condition.
- **Automation dependencies:** The runnable RSS and HTTP examples declare `feedparser` and `requests` in project metadata and are covered by import/compile integrity tests.

### Verification

- `uv run pytest -q`: `108 passed`.
- Nested changed Python compilation and `git diff --check` pass. Root integration tests and the consolidated finding-by-finding record are maintained in `../docs/archive/20260831-PLAN.md`.

Live provider calls, authenticated integrations, and broad Morphling owner mode were not exercised in this remediation pass.

## [2.2.0] - 2026-01-22
### Added
- **Swarm Orchestration:** `bin/dhp-swarm.py` for parallel execution with streaming output and verbose logging.
- **LangGraph Orchestration:** `orchestrator/graph_runner.py` and `workflows/graphs/strategy_tech_handoff.py`.
- **Streamlit UI:** `ui/app.py` for launching graphs and reviewing inline logs.
- **Extended Roster:** Documented 68 specialists total (41 core + 27 extended) across 7 departments.

### Changed
- **Documentation:** Updated counts, commands, output paths, and model routing defaults across AI-Staff-HQ docs.
- **Model Routing:** Documented per-role model variables with optional brand override.

## [2.1.0] - 2025-12-18
### Added
- **Local Validation Tooling:** A CLI linter (`tools/validate_specialist.py`) to validate specialist YAML structure.
- **Package Management:** Adopted `uv` for dependency management.
- **Documentation:** New `prompt_analysis.md` artifact analyzing project prompting strategy.

### Changed
- **Directory Structure:** Consolidated `staff/technical` into `staff/tech` and `staff/creative` into `staff/producers`.
- **Documentation:** Updated all counts and paths in `README.md`, `staff/README.md`, and `docs/QUICK-REFERENCE.md`.
- **Specialist Schema:** Standardized quoting for mottos and descriptions in YAML files.
- **Cognitive Accessibility:** Rewrote `GETTING-STARTED.md` from multi-path learning framework to unambiguous standard operating procedure.
- **Personal Documentation:** Shifted `README.md` framing from "your workforce" to "MY workforce" - personal infrastructure focus.
- **Quick Reference:** Reframed "Common Mistakes" as "Rules of Engagement" in `docs/QUICK-REFERENCE.md`.
- **Phase 2 Complete - Workflow Mastery:**
  - Deep dive sections completed for all core 41 specialists with comprehensive deliverables, knowledge areas, and workflows
  - Added inter-specialist workflow documentation: `strategy-tech-handoff.md` and `content-optimization-loop.md`

### Removed
- **Community Platform:** Removed "Community Contribution Platform" from roadmap to focus on local tooling.
- **Legacy Directories:** Deleted `staff/technical` and `staff/creative` folders.
- **Placeholder:** Removed empty `main.py`.

## [2.0.0] - 2025-10-01
### Added
- **Core Team:** Added 5 essential specialists as foundational examples.
- **Templates:** "Bring Your Own Staff" templates for creating new specialists.

### Changed
- **Framework Refactor:** Major refactor to "Lean and Extensible" architecture.
- **Documentation:** Streamlined all documentation for v2.0.0 launch.
