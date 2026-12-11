# Getting started

Use one specialist for the first task. You can add orchestration when a task
needs distinct contributions or dependencies. Run the commands below from the
AI-Staff-HQ directory.

## Set up once

The project requires Python 3.12 or newer and `uv`.

```bash
uv sync
```

Create your private environment file if it does not already exist:

```bash
cp -n .env.example .env
```

Add your `OPENROUTER_API_KEY` to `.env`. See
[MODEL_CONTROL.md](MODEL_CONTROL.md) for other supported configuration and model
selection. Keep the key private. Chat and workflow commands send requests to the
configured provider.

## Start and resume a conversation

```bash
uv run tools/activate.py copywriter
```

Describe what you want, include necessary context, and say what would make the
answer useful. You do not need to type a specialist's name inside each message.

Use `/exit` to leave the chat. To return to the same specialist's latest saved
conversation:

```bash
uv run tools/activate.py copywriter --resume last
```

Use `/clear` inside a chat to start fresh. Saved conversations live under
`~/.ai-staff-hq/sessions/` when persistence is enabled; include that directory in
your normal local backup. The [README](README.md#saved-work) explains the saved
transcript and model-context distinction.

For a single answer:

```bash
uv run tools/activate.py software-architect -q "Help me simplify this local writing tool. Give me three options and a recommendation."
```

List the active specialists with `uv run tools/activate.py --list`, or consult
[the directory](docs/QUICK-REFERENCE.md). Use
`uv run tools/activate.py --help` for all CLI options.

## Use the Planning Swarm when useful

For work that benefits from several specialist contributions:

```bash
uv run workflows/planning_swarm.py "Plan a local tool that helps me resume unfinished writing."
```

The workflow selects from the active roster. Review its final output against your
intended outcome; completion status is not a guarantee of correctness. See
[the orchestration guide](docs/phase4.md) for other workflows and
[the eval guide](docs/planning_swarm_evals.md) for focused checks when changing
planning behavior. Running evals is not required before everyday use.

## Optional dashboard

```bash
uv sync --extra ui
uv run streamlit run ui/app.py
```

The dashboard provides a local interface to project workflows. Model requests
still use the configured provider. Stop the local server with `Ctrl+C` in the
terminal where it is running.

## Optional use in another chat tool

If working in a chat tool is more convenient, open one specialist's YAML file
from [the directory](staff/README.md) and provide its contents as context. Then
state the task naturally. No special activation phrase is required.

That supplies the specialist instructions; the external chat tool controls its
own persistence and available tools. It does not start this repository's CLI or
workflows. For a team task, the Chief of Staff definition can help draft a plan;
provide any other specialist definitions the external tool needs.

## Create a specialist only when the existing library does not fit

1. Copy a relevant existing `.yaml` definition from `staff/` to a new file in the
   appropriate department (for example, `staff/tech/my-specialist.yaml`), or copy
   only the fenced YAML block from
   [the template](templates/persona/new-staff-member-template.md). Renaming the
   whole Markdown template to `.yaml` leaves invalid YAML.
2. Update the specialist name, role, expertise, capabilities, and other relevant
   fields. The filename provides the slug and the folder provides the department.
   Spend most of your effort on `decision_rules`: a few specific, checkable rules
   for the role (for example, "Recommend one option; compare at most two
   alternatives"). They change output more than the identity or expertise lists.
3. Validate the new file. For the example path above:

   ```bash
   uv run tools/validate_specialist.py staff/tech/my-specialist.yaml
   ```

4. Review [the roster configuration](config/specialist_roster.yaml) separately
   before changing default selection. A new file does not by itself justify
   expanding the active team.

For development changes, follow [AGENTS.md](AGENTS.md): use targeted checks for
changed behavior, keep live provider calls deliberate, and leave full suites or
long-running checks for Ryan to run locally when needed.
