# AI-Staff-HQ

AI-Staff-HQ is Ryan's local, single-user toolkit for working with reusable AI
specialists. It preserves useful conversations and provides structured workflows
when a task needs several kinds of work. The aim is a useful result with less
repeated explanation and an easy way to resume.

Start with one specialist. Use the Planning Swarm when task dependencies or
separate specialist contributions justify orchestration. The default active
roster contains 12 specialists; the full library contains 68 (12 active,
51 experimental, and 5 archived). Selection lives in
[config/specialist_roster.yaml](config/specialist_roster.yaml).

## Start or resume

Run these from the project directory after [first-time setup](GETTING-STARTED.md).
Chat and workflow requests use the configured external model provider.

Start a conversation:

```bash
uv run tools/activate.py copywriter
```

Resume that specialist's most recent saved conversation:

```bash
uv run tools/activate.py copywriter --resume last
```

Get one answer:

```bash
uv run tools/activate.py software-architect -q "Give me three practical ways to simplify this local tool."
```

Give the intended outcome, essential context, and useful output format. Natural
language and dictation are fine; no activation phrase is required. Inside a chat,
use `/exit` to leave and `/clear` to start fresh. Use `--help` for CLI options.

## Choose a specialist

```bash
uv run tools/activate.py --list
```

| Need | Start with |
| --- | --- |
| Clarify priorities or coordinate a plan | `chief-of-staff` |
| Draft or revise writing | `copywriter` |
| Design a local software change | `software-architect` |
| Reduce repetitive work | `automation-specialist` |
| Interpret supplied numbers | `data-analyst` |
| Review a result against criteria | `quality-control-specialist` |

The [specialist directory](docs/QUICK-REFERENCE.md) describes the broader library.
Experimental and archived definitions remain available to inspect:

```bash
uv run tools/activate.py --list --tier experimental
uv run tools/activate.py --list --tier archived
```

## Plan work with several specialists

```bash
uv run workflows/planning_swarm.py "Plan a small local tool that helps me resume unfinished writing."
```

The Planning Swarm uses the active roster by default. See
[orchestration instructions](docs/phase4.md) for graph workflows, experimental
selection, and approval behavior.

The CLI leaves its final output on stdout. Exit status is `0` only for a
`COMPLETED` run; failed, blocked, or unrecognized outcomes exit with `1`. Available
output alone does not mean the workflow succeeded or that its conclusions are
correct. Review the evidence and task-specific acceptance criteria before relying
on a generated result.

## Saved work

With persistence enabled, specialist conversations are stored under
`~/.ai-staff-hq/sessions/<specialist>/`. Keep that directory in your normal local
backup; it is outside this repository. Resume with the same specialist name.
Saved transcripts and the model's working context are different: the transcript
retains appended messages while the model sees the configured recent-history
window.

### Persistence contract for developers

Saved sessions retain the complete appended transcript; the model receives the
configured recent-history window. Repeated messages are separate events, and
concurrent saves preserve both writers' appends. Older session files remain
readable and receive event IDs when next saved.

Configure session persistence before creating a conversation state and keep that
setting fixed for its lifetime. Disabled persistence retains only the bounded
model context, with no pending transcript queue. If a caller disables saving
mid-session, the next add or save discards pending events; reenabling it does not
reconstruct the discarded transcript. Start a new state to change persistence
mode intentionally.

## Configuration and verification

[MODEL_CONTROL.md](MODEL_CONTROL.md) owns model selection, routing, fallback
settings, and execution limits. Configure credentials in `.env` using
[.env.example](.env.example). Provider availability and model IDs change; a saved
configuration is not evidence that a model is currently available.

Use focused offline checks for the behavior being changed. The
[planning eval guide](docs/planning_swarm_evals.md) describes deterministic
parsing/routing fixtures and the separate live-capture operation. Passing these
checks does not establish live model quality, browser accessibility, or whether a
result meets Ryan's needs. Full suites and long-running checks are run locally by
Ryan when needed; coding assistants follow [AGENTS.md](AGENTS.md).

## Further reference

- [Getting started](GETTING-STARTED.md): setup, optional dashboard, external chat,
  and creating a specialist.
- [Quick reference](docs/QUICK-REFERENCE.md): task-to-specialist cheat sheet and
  roster tier overview.
- [Specialist library](staff/README.md): department directories and YAML files.
- [Workflow guide](workflows/README.md): available workflow material.
- [Planning evals](docs/planning_swarm_evals.md): focused fixture checks and
  live capture notes.
- [Brand and marketing kit](docs/brand/README.md): visual and verbal identity,
  usage guides, market position, local specimens, and captured CLI demos.
- [Release checklist](docs/FINALIZE.md): owner review and public rollout steps.
- [Contribution policy](docs/CONTRIBUTING.md): scope of this personal project.
- [Historical material](archive/README.md): earlier designs and status records.
