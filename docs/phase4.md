# Phase 4: Orchestration & Optional Dashboard

This guide covers multi-agent orchestration entrypoints (Planning Swarm and fixed/dynamic LangGraph workflows) and the optional local Streamlit dashboard.

Start with a single specialist (`uv run tools/activate.py <specialist>`) when one role can handle the job. Use orchestration when distinct contributions, dependencies, or a separate review pass justify additional model calls. All requests go to your configured external model provider.

## What’s Included
- `workflows/planning_swarm.py` — flagship Planning Swarm built on `SwarmRunner` (`orchestrator/swarm_runner.py`) and the 12-role active roster.
- `orchestrator/graph_runner.py` — helper for building LangGraph workflows with approvals, semantic run logging, and agent caching.
- `workflows/graphs/strategy_tech_handoff.py` — Strategy → Tech → Executive Brief graph (`market-analyst` → `software-architect` → `chief-of-staff`).
- `workflows/graphs/strategic_planning.py` — Strategy → Creative → Executive Brief graph (`market-analyst` → `creative-strategist` → `chief-of-staff`).
- `workflows/graphs/cos_orchestration.py` and `workflows/graphs/code_feature.py` — importable dynamic Chief of Staff and feature-planning graphs (with built-in demos).
- `ui/app.py` — optional local Streamlit dashboard for running supported workflows and viewing execution logs.

## Install (with optional extras)
```bash
# Base (includes langgraph for orchestration)
uv sync

# UI extra if you want Streamlit
uv sync --extra ui
```

## Run the flagship swarm via CLI
```bash
uv run workflows/planning_swarm.py "Turn this vague idea into a plan"
```
- Uses the active roster (`config/specialist_roster.yaml`) by default; pass `--experimental` to opt into the experimental tier.
- Common flags: `--max-parallel`, `--budget`, `--model`, `--temperature`, `--require-approval`, `--no-auto-approve`, `--verbose`, and `--stream`.
- Exit status is `0` only when the run reaches `COMPLETED`; failed, blocked, or unrecognized terminal states exit with `1`. Review output against your task criteria before relying on it.
- See the [captured live Planning Swarm walkthrough](brand/planning-swarm.html) for an example of a live rerun, review pass, and editing pass.

## Evaluate the flagship swarm
```bash
uv run workflows/planning_swarm_eval.py
```
- Runs deterministic fixture-based checks for planning quality.
- Use this before changing the active roster or matching heuristics.
- See [planning_swarm_evals.md](./planning_swarm_evals.md) for tuning guidance.

## Run the graph workflows via CLI
```bash
uv run workflows/graphs/strategy_tech_handoff.py "Build an AI fitness coach app" --auto-approve
```
- Use `--auto-approve` to skip interactive approval gates.
- `--model` and `--temperature` propagate to all specialists.
- Model calls inherit OpenRouter fallback chains (`fallback_models` in `config/model_routing.yaml`), bounded timeouts, and retries via `ModelRouter.create_llm`.
- Tool-using agents execute via modern `langchain.agents.create_agent` (LangGraph v1) with execution bounds (`AGENT_MODEL_CALL_LIMIT`, `AGENT_TOOL_CALL_LIMIT`, `AGENT_RECURSION_LIMIT`).
- Logs: `~/.ai-staff-hq/runs/<workflow>__<brief>__<run_id>.json` (`RUNS_DIR`); callers may pass their own `log_dir`.

## Run the optional Streamlit UI
```bash
uv run streamlit run ui/app.py
```
- Select **Flagship Planning Swarm** or one of the graph workflows, then configure auto-approval, model override, temperature, and experimental staff in the sidebar.
- The CLI remains the primary workflow surface. The current dashboard displays a generic run-complete banner whenever a workflow returns a result dictionary, even if a Planning Swarm run reported a blocked or failed status—inspect the raw result status and execution log before treating an output as completed.

## Extend with new graphs
1) Start with `build_state_graph()` from `orchestrator/graph_runner.py`.
2) Create nodes via `runner.make_agent_node(...)` and optional gates with `runner.make_approval_node(...)`.
3) Compile with LangGraph and invoke via `GraphRunner.run_graph`.
4) Save your graph under `workflows/graphs/` and document run instructions in this file.
