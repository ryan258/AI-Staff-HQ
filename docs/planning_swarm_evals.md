# Planning Swarm Evals

This repo now includes a deterministic eval harness for the flagship planning swarm.

## Why It Exists

The active roster is intentionally small. That only works if changes to:

- roster membership
- capability names
- matching heuristics
- task dependency logic

can be checked against a stable set of planning cases.

These fixtures check whether recorded planning output still satisfies specified
parsing, routing, and dependency expectations after a change. They are regression
evidence for those contracts, not a measurement of live model quality or the
usefulness of a completed plan. Review actual results against the task's intended
outcome separately—for an example of a live rerun paired with review and editing
passes, see the [Planning Swarm walkthrough](brand/planning-swarm.html).

## What It Tests

The starter suite checks:

- task parsing success vs fallback behavior
- task count discipline
- warning count from task validation
- top specialist choice for representative tasks
- execution-wave shape, including parallelizable work
- how often work collapses back to `chief-of-staff`

## Run It

```bash
uv run workflows/planning_swarm_eval.py
```

For machine-readable output:

```bash
uv run workflows/planning_swarm_eval.py --json
```

## How To Use Results

Specialist choice works in two steps. The planner names a `specialist` for each
task from the roster (slug plus role title); a valid pick wins. Otherwise
`orchestrator/capability_index.py` scores the task's capabilities by word
overlap, weighted by how rare each word is on the roster and by where it
appears (role title 3, capability name 2, expertise 1.5, descriptions and
tasks 1). Abbreviations such as `qa` and `ux` are expanded first. Fixtures
without a `specialist` field test the word scoring alone.

If a case fails on specialist choice:
- check whether the active roster is missing the right role
- check whether the role title or capability wording in the YAML is too vague
- check whether a common word (for example "architecture") is carrying the match

If a case fails on wave count or parallel waves:
- inspect task dependencies
- look for tasks that should be independent but were chained together
- look for tasks that should be sequential but were left independent

If a case falls back to `chief-of-staff` too often:
- the active roster may be too small for that use case
- or the planner is emitting capability labels that do not map cleanly to the roster

## Add Real Briefs One By One

Start with the scaffold file:

- [planning_swarm_real_briefs.yaml](../evals/planning_swarm_real_briefs.yaml)

Replace the placeholder brief with one of your real rough prompts, then capture
the planner output and baseline expectations. Capture calls the live model
provider and writes the selected case file; use it deliberately, separately from
ordinary deterministic fixture checks:

```bash
uv run workflows/planning_swarm_capture.py --case your-case-id
```

That command will:

- run the live planner on the selected real brief
- store the raw planner response in the case file
- generate an `expect` block from the observed behavior

The generated `expect` block records observed behavior; it does not certify that
behavior as desirable. Review the captured response and expectations against the
brief before accepting the baseline. Preserve a useful baseline when evaluating a
change instead of regenerating expectations just to make a failure pass.

After review, replay the case as a deterministic fixture:

```bash
uv run workflows/planning_swarm_eval.py --cases evals/planning_swarm_real_briefs.yaml
```

If you want to regenerate a case after changing the active roster or model:

```bash
uv run workflows/planning_swarm_capture.py --case your-case-id
```

## Where To Edit

- Eval cases: [planning_swarm_cases.yaml](../evals/planning_swarm_cases.yaml)
- Real briefs: [planning_swarm_real_briefs.yaml](../evals/planning_swarm_real_briefs.yaml)
- Eval runner: [planning_swarm_eval.py](../workflows/planning_swarm_eval.py)
- Capture workflow: [planning_swarm_capture.py](../workflows/planning_swarm_capture.py)
- Active roster: [specialist_roster.yaml](../config/specialist_roster.yaml)

Keep the suite small and opinionated. Add cases only when they represent a real planning pattern you care about preserving.
