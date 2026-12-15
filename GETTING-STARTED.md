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

With the dotfiles aliases loaded (open a new terminal, or `source ~/.zshrc`),
these work from any folder. Without them, run from this folder with
`uv run tools/activate.py` in place of `hq`.

```bash
hq copywriter
```

Say what you want, include the context it needs, and say what a useful answer
looks like, for example: "Tighten the intro of my Building Specialist Personas
lesson. Two sentences, plain words, steps unchanged." You do not need to type a
specialist's name inside each message.

Use `/exit` to leave the chat. To return to the same specialist's latest saved
conversation:

```bash
hq copywriter --resume last
```

Use `/clear` inside a chat to start fresh. Saved conversations live under
`~/.ai-staff-hq/sessions/` when persistence is enabled (workflow runs use
`~/.ai-staff-hq/run-sessions/`); the dotfiles `backup_data.sh` keeps a local
copy. The [README](README.md#saved-work) explains the saved transcript and
model-context distinction.

For a single answer, add `-q`. To include something you copied, use `-q -` and
pipe it in, instruction first. Piped text stays out of the process list, where
other programs could read a command's arguments:

```bash
hq chief-of-staff -q "Low-energy day. Pick one: finish the consultation intake page, record the next Learn lesson, or clear email. Give lettered choices."
(echo "Make this shorter and plainer, same meaning:"; pbpaste) | hq copywriter -q -
```

`hq --list` shows the active specialists, and the
[README table](README.md#choose-a-specialist) gives an example for each.
`hq --help` lists every option.

## Use the Planning Swarm when useful

For work with parts that need different specialists (`hqplan`, or
`uv run workflows/planning_swarm.py` from this folder):

```bash
hqplan "Plan the next Learn lesson from outline to finished draft, in pieces I can do on low-energy days." --budget 40000
```

The workflow selects from the active roster. If the budget runs out, `final.md`
lists the finished task files and the terminal names the most complete one;
`hqplan --resume` finishes the run, reusing the tasks that already finished.
Review the final output against your intended outcome; completion status is not
a guarantee of correctness. See [the orchestration guide](docs/phase4.md) for
other workflows and [the eval guide](docs/planning_swarm_evals.md) for focused
checks when changing planning behavior (`hqeval` runs them). Running evals is not
required before everyday use.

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
   Add `does_not_own` (work the role refuses, naming who owns it) and
   `escalate_when` (when it stops for a person). Active specialists need all
   three; the validator checks.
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
