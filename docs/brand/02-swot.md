# Market position and SWOT

November 12, 2026 · Owner decision brief

**Lead with the return to work.** The clearest public demonstration is a solo maker opening a saved conversation with the same specialist and making the next revision. Use the Planning Swarm as a second example when a brief needs distinct contributions. The proposed position is a small local toolkit for repeat work with AI specialists. Demand for this combination remains a hypothesis.

The review uses the current checkout at `5774d16` for product evidence and published documentation for alternatives. Competitive observations describe documented capabilities. Audience fit, switching pressure, and messaging implications are judgments. The review includes no adoption or revenue estimates, hands-on competitor tests, provider runs, or accessibility acceptance.

## Alternatives the reader may already use

| Alternative | Documented offer | Implication for AI Staff HQ |
| --- | --- | --- |
| **ChatGPT Projects** · General-purpose hosted workspace | Groups chats, files, and instructions for recurring tasks. Project memory can draw on related conversations under documented settings. [Projects in ChatGPT](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) | A reader already using Projects can keep working there with little setup. Show why seeing the role definition and retaining session files on the computer matter for this specific task. |
| **Open WebUI** · Self-hosted AI interface | Connects to local or cloud models. Workspace presets combine system prompts with tools, skills, and knowledge. [Open WebUI overview](https://docs.openwebui.com/) · [Workspace](https://docs.openwebui.com/features/workspace/) | This is the closest overlap on local operation and reusable roles. Show the included roster and the concrete one-specialist-to-planning path. Reserve offline model claims for systems that support and demonstrate that path. |
| **Claude Code custom subagents** · Terminal agent tooling | Supports reusable subagent definitions with scoped configuration, model and tool settings, optional persistent memory, and a documented resume path. [Custom subagents](https://code.claude.com/docs/en/sub-agents) | Terminal users already have an agent-based option. Show how AI Staff HQ's preconfigured roles support recurring writing and planning alongside code-oriented work. |
| **CrewAI** · Agent workflow framework | Provides collaborative crews for task execution and flows with state persistence and resume options. [Crews](https://docs.crewai.com/v1.15.40/en/concepts/crews) · [Flows](https://docs.crewai.com/v1.15.40/en/concepts/flows) | Workflow authors may value broader building blocks. AI Staff HQ can show a preconfigured roster and planning workflow that can be used with a brief and a command. |
| **Sintra** · Business-oriented role assistants | Markets named assistants for business roles such as copywriting and analytics, with shared context through Brain AI. [Sintra product overview](https://sintra.ai/) | Role-based assistants are already legible to buyers. Keep “staff” as the brand metaphor and show a human choosing, resuming, and reviewing the work. “AI employees” would create expectations about ongoing business operations. |
| **Saved prompts and notes** · Existing workflow | A person can keep role prompts, decisions, and next steps in files or a note app, then reuse them in a chat tool. This is a workflow comparison. | The toolkit has to earn its setup by making return visits easier. A simple prompt file is a credible baseline for that test. |

Each part of the offer has alternatives. The potential distinction is how the included roles, short commands, local session files, and optional structured planning fit together for one person. This is a positioning judgment, with differentiation still to test.

## SWOT

### Strengths · Internal

- **A concrete return path.** The CLI can reopen a saved conversation by specialist and session. Local JSON files give the operator a place to include sessions in ordinary backups. The transcript and the bounded working context have a documented distinction. [CLI](../../tools/activate.py) · [Saved work](../../README.md#saved-work)
- **Reusable roles with a small default roster.** Editable YAML definitions make the role and working instructions inspectable. Twelve active specialists keep the first choice bounded. The rest of the library remains available for deliberate exploration. [Roster](../../config/specialist_roster.yaml) · [Specialist directory](../../staff/README.md)
- **Two routes for different task sizes.** One specialist is enough for a focused request. Planning Swarm supports work with dependencies, uses a curated roster by default, and provides a programmatic completion signal. [Entry points](../../README.md#start-or-resume) · [Planning Swarm](../../workflows/planning_swarm.py)
- **A clear design constraint.** Ryan's own need for fewer repeated instructions and an easy way back keeps the project focused. That gives the brand a specific origin and a practical way to judge changes. [Operating contract](../../AGENTS.md)

### Weaknesses · Internal

- **Initial setup is substantial for a new reader.** Python, `uv`, the command line, and provider credentials are required on the documented first-run path. The dashboard is optional and has its own setup step. [Getting started](../../GETTING-STARTED.md)
- **Continuity has a defined scope.** Resuming a specialist conversation and retaining a run log serve different jobs. Broad cross-project memory, automatic next-step recovery, and searchable project history need separate evidence. [Saved work](../../README.md#saved-work) · [Roadmap](../../ROADMAP.md)
- **The proof base is narrow.** The fixture harness checks parsing, role selection, and dependencies. There is no comparative task or accessibility study in the evidence reviewed. The Streamlit result view also shows a generic completion banner for a returned result, even when the Planning Swarm can return a failed or blocked status. Make the CLI the primary demo surface and verify status handling before relying on the dashboard to show successful outcomes. [Fixture guide](../planning_swarm_evals.md) · [Dashboard](../../ui/app.py) · [CLI exit status](../../workflows/planning_swarm.py)
- **Old framing competes with the current purpose.** Repository metadata notes and the historical launch draft emphasize an AI workforce. The current README describes reusable specialists for one person's work. The checkout has no tracked project license file, and external support terms are unspecified. [Current README](../../README.md) · [Historical metadata draft](../../meta/repository-metadata.md) · [Contribution guide](../CONTRIBUTING.md)

### Opportunities · External hypotheses

- **Show a job readers recognize.** A two-session writing demo gives people a way to judge whether it helps with interrupted work. Pair it with a short, copyable command and a transcript cleared for sharing.
- **Reach people who already favor editable local tools.** Terminal-comfortable writers, builders, and researchers can understand versioned role instructions and session files without a long category explanation. A specialist anatomy example can show what they could inspect or adapt under the selected license.
- **Use the project as a shareable example of accessible workflow design.** Short commands, a plain-language brief, and a visible return path are concrete practices people can assess. Invite feedback on those practices when Ryan chooses to share the work.
- **Make the provider boundary part of setup literacy.** Explain which files are stored on the computer and where requests are processed. That helps people make an informed choice when comparing hosted chat, a local interface, and this toolkit.

### Threats · External

- **Existing tools cover related needs.** Hosted workspaces group chats and reuse context. Self-hosted tools offer reusable presets and local model options. Terminal agents offer reusable roles and resumption. Readers may see little gain from changing a workflow they already know. [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Open WebUI](https://docs.openwebui.com/features/workspace/) · [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)
- **Provider behavior can drift.** Availability, limits, cost, routing, and data practices can differ across models and endpoints. OpenRouter fallback can change the model that handles a request. A dated walkthrough may therefore need a refresh. [Model control](../../MODEL_CONTROL.md) · [Model fallbacks](https://openrouter.ai/docs/guides/routing/model-fallbacks) · [OpenRouter privacy policy](https://openrouter.ai/privacy/)
- **Workforce language creates an expectation gap.** Existing business assistants advertise role ownership, integrations, and shared memory. An “AI employee” pitch could attract people looking for unattended operations or customer support. [Sintra product overview](https://sintra.ai/)
- **Public attention can create support work.** Broad install promises or an enterprise-style launch could create expectations about compatibility, uptime, and response times. Keep the initial material proportional to a personal project. [Contribution guide](../CONTRIBUTING.md)

## Priority actions

| Order | Action | Evidence or decision to capture |
| --- | --- | --- |
| **1** | Put the start-and-resume example first in the README story, landing draft, and demo. Use a small writing task and a clear review step. | A reader can describe what the tool does, which role they would try, and what happens when saving is enabled. |
| **2** | Put Python, `uv`, the provider key, and the external model-request disclosure beside the quickstart. Resolve the public name and licensing language before making distribution claims. | Ryan chooses public name use, destinations, and any license language. The current install instructions are the source for prerequisite copy. |
| **3** | When Ryan chooses to verify it, rehearse the two-session demo on an intended setup. Try a fresh conversation, a real pause and return, then a specific revision. Try a saved-prompt-and-notes baseline for the same task. | Record steps, repeated input, time to return, and whether the revision met its brief. Document the environment and configuration. A few observations can guide the copy without supporting a universal savings claim. |
| **4** | Add one bounded Planning Swarm example for a brief with clearly different contributions. Include its exit status, what the plan contains, and the operator's review. | A reviewed result shows the value of that plan. Check the distinction between a completed run and a blocked or failed run before showing dashboard status. |
| **5** | If the project is shared, start with a repository overview or a practitioner write-up aimed at technical solo makers. Revisit scope only when feedback reveals a recurring problem the project should solve. | Track where readers get stuck, whether anyone returns to a saved session, and what support they request. Collect examples with consent and keep private work out of public materials. |

[Brand strategy and claim guide](01-strategy.md)
