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

After [first-time setup](GETTING-STARTED.md), the dotfiles aliases work from any
folder. Without them, run from this folder and replace `hq` with
`uv run tools/activate.py` and `hqplan` with `uv run workflows/planning_swarm.py`.
Requests go to the configured model provider.

```bash
hq copywriter                  # chat with one specialist
hq copywriter --resume last    # pick up where you left off (shows your last exchange)
hq copywriter --sessions       # recent chats with their first line; resume one by ID
hq --list                      # the 12 active specialists
```

Say what you want, any context, and the shape of answer you need. Dictation is
fine; there is no activation phrase. Inside a chat, `/exit` leaves and `/clear`
starts fresh.

## Choose a specialist

For one answer, add `-q`. Type requests that hold nothing private; pipe in
anything you copied (below), which keeps it out of the process list.

| When you want to | Ask | For example |
| --- | --- | --- |
| Pick what fits today's energy | `chief-of-staff` | `hq chief-of-staff -q "Low-energy day. Pick one: finish the consultation intake page, record the next Learn lesson, or clear email. Give lettered choices."` |
| Tighten a lesson, prompt or page | `copywriter` | Pipe the copied lesson in (below) |
| Check a draft before it goes up | `quality-control-specialist` | Pipe the copied draft in (below) |
| Keep a routine working in a bad week | `productivity-architect` | `hq productivity-architect -q "My startday and goodevening routine falls apart in bad weeks. Give me a three-step minimum I can still do."` |
| Find a pattern in your own numbers | `data-analyst` | Pipe the copied ratings in (below) |
| Check what research actually says | `academic-researcher` | `hq academic-researcher -q "What does research say about heat sensitivity and fatigue in MS? Cite precisely and mark anything unverified."` |
| Design a change to your tools | `software-architect` | `hq software-architect -q "Smallest way to add four drift tests per AI Staff HQ specialist: where the cases live and how I run them."` |
| Script a repeated chore | `automation-specialist` | `hq automation-specialist -q "Script that files last week's voice memos into dated folders, with --dry-run."` |
| See who else offers what you offer | `market-analyst` | `hq market-analyst -q "Who else offers free 30-minute AI workflow calls for people with limited energy? Three to five alternatives, including doing nothing."` |
| Set the voice for a page | `brand-builder` | `hq brand-builder -q "Voice guide for the blog's consultation page: words to use, words to avoid, one before and after."` |
| Pitch a creative idea | `creative-strategist` | `hq creative-strategist -q "Three concepts for a four-panel comic where an AI boss works exactly as intended. Recommend one I can finish in one burst."` |
| Stress-test a plan | `scenario-planner` | `hq scenario-planner -q "What could break my Sunday reset plan? Include one ordinary failure and one cheap hedge for each."` |

When the request includes something you copied, `-q -` reads it from a pipe.
Put the instruction first, then the clipboard:

```bash
(echo "Cut this lesson intro to two sentences a tired reader gets at once. Leave the steps alone:"; pbpaste) | hq copywriter -q -
(echo "Check this lesson has Outcome, Low-Energy Version, Practice and Review Checklist. Verdict first:"; pbpaste) | hq quality-control-specialist -q -
(echo "30 days of energy and fog ratings. Any weekday pattern? Treat it as one person's data:"; pbpaste) | hq data-analyst -q -
pbpaste | hq copywriter -q -    # the clipboard already holds the whole request
```

Each specialist says when a request is outside its job and who should take it,
and stops for you on health, money, publishing and other calls that are yours.
The [specialist directory](docs/QUICK-REFERENCE.md) covers the wider library;
`hq --list --tier experimental` and `hq --list --tier archived` show the rest.

## Plan work with several specialists

Use `hqplan` when a job has parts that need different specialists and an order:

```bash
hqplan "Plan the next Learn lesson from outline to finished draft, in pieces I can do on low-energy days." --budget 40000
```

Dictated or copied briefs can be piped in. A brief file needs a full path,
because the alias runs from the AI Staff HQ folder:

```bash
pbpaste | hqplan --budget 40000
hqplan -f ~/Projects/cyborg/my-ms-ai-blog/drafts/next-lesson-brief.md --budget 40000
```

`--budget` caps tokens for the whole run. A five-task plan stopped at 20,000
before its review and final steps; about 40,000 lets one finish (an estimate
from one run). When a run stops early (budget, provider error, Ctrl-C),
`final.md` lists the finished task files and the terminal names the most
complete one. Finish it without paying for that work again:

```bash
hqplan --resume --budget 15000        # the last run
hqplan --resume 20261215_190119_5899c070   # a run ID, or a run folder path
```

Resume reruns only the unfinished tasks, then the final combining step, in the
same run folder. `--budget` covers only that remaining work. The Planning Swarm uses the active
roster by default. See [orchestration instructions](docs/phase4.md) for graph
workflows, experimental selection, and approval behavior.

Each run is saved under `~/.ai-staff-hq/runs/`: a private JSON log plus a folder
of the same name holding `brief.md`, `final.md` and one
`tasks/<task>-<specialist>.md` file per task. The last terminal line names the
folder; `--output DIR` chooses another. Task success comes from execution, not
from the reply text. Exit status is `0` only for a `COMPLETED` run; failed,
blocked, or unrecognized outcomes exit with `1`. Available output alone does not
mean the workflow succeeded or that its conclusions are correct. Review the
evidence and task-specific acceptance criteria before relying on a generated
result.

## Saved work

With persistence enabled, specialist conversations are stored under
`~/.ai-staff-hq/sessions/<specialist>/`. Workflow and swarm runs keep their
specialists' transcripts separately under `~/.ai-staff-hq/run-sessions/`, so
`--resume last` returns to your own chat. `~/.ai-staff-hq/` is outside this
repository; the dotfiles `backup_data.sh` keeps a local-only archive of it. Resume with the same specialist name.
Saved transcripts and the model's working context are different: the transcript
retains appended messages while the model sees the configured recent-history
window.

Old run transcripts, run logs and interaction logs build up. Preview what is
older than 90 days, then delete it with `--apply` (saved chats stay unless you
add `--include-chats`):

```bash
uv run tools/prune.py
```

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
