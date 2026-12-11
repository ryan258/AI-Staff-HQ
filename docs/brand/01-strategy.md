# AI Staff HQ brand strategy

Working strategy for owner review · November 12, 2026

## Position

**A local toolkit for working with reusable AI specialists.**

AI Staff HQ helps people who work on their own start with a role suited to the task, return to a saved conversation, and run a structured planning workflow when the brief needs several kinds of work.

**Campaign line**  
Give the work a place to come back to.

**First-use promise**  
Start a conversation with a specialist. If saving is enabled, reopen it with the same specialist when you're ready.

**Brand character**  
Calm, practical, and candid. A useful session can be one question, a draft to review, or a clear place to stop. Give people a visible next step and explain what will be sent to their model provider.

The project remains a local, single-user tool. The marketing goal is to help the right readers understand the workflow and decide whether it fits. Pricing, licensing, distribution, and support commitments are owner decisions. [Project purpose and contribution policy](../../README.md) · [Contribution guide](../CONTRIBUTING.md)

## Audience and jobs

| Audience | Situation | What to show first |
| --- | --- | --- |
| **Primary** · Terminal-comfortable solo makers with recurring writing, research, or software planning work | They return to the same tasks across multiple sittings and want repeatable instructions and a visible record. | Ask Copywriter to draft a short description. Exit, then reopen its latest saved conversation and ask for one concrete revision. |
| **Secondary** · Local-tool builders and workflow tinkerers | They want to inspect a role, tune its instructions, or see how a brief is routed across specialists. | Open a specialist YAML file and show the role, capabilities, and workflow. Then show a small Planning Swarm example. |
| **Design audience** · Ryan as the returning operator | Typing and repeated setup consume capacity. Interruption can come before the work is finished. | One short command, a prompt stated in ordinary language, and a clear path back to the same specialist. |

The public audience is a positioning hypothesis. The kit can demonstrate how the project works. It has no market demand, conversion, usability, or accessibility acceptance data.

## Message hierarchy

| Order | Message | Product evidence |
| --- | --- | --- |
| **1. Choose a specialist** | Start with the role that matches the job. Use Copywriter for a draft or Software Architect for a design review. | The CLI supports an interactive chat or a one-shot question. The active roster has 12 roles at this revision. Role instructions are available as editable YAML. [CLI](../../tools/activate.py) · [Roster](../../config/specialist_roster.yaml) · [Specialist directory](../../staff/README.md) |
| **2. Return to saved work** | With saving enabled, reopen the last conversation for that role. | The CLI accepts `--resume last` or a session ID. Session files default to `~/.ai-staff-hq/sessions/<specialist>/`. The model receives a bounded portion of the saved history. [Quickstart](../../GETTING-STARTED.md#start-and-resume-a-conversation) · [Persistence contract](../../README.md#saved-work) |
| **3. Bring in more help when the task calls for it** | Use Planning Swarm when a brief has dependencies or needs distinct specialist contributions. | The workflow selects from the active roster by default, runs work in dependency order, and can synthesize the results. The CLI reports unsuccessful runs through its exit status. [Planning Swarm](../../workflows/planning_swarm.py) · [Orchestration guide](../phase4.md) |
| **4. Make the boundary visible** | The tool runs on your computer. Model requests go to the configured provider. | The setup guide requires Python 3.12+, `uv`, and a provider key for chat and workflows. The router prefers OpenRouter when configured and supports direct OpenAI as documented. [Setup](../../GETTING-STARTED.md#set-up-once) · [Model control](../../MODEL_CONTROL.md#provider-and-model-availability) |

Use the first two messages in the hero and first-run demo. Put the provider disclosure beside setup. Introduce the Planning Swarm after the single-specialist path is clear. Use the optional dashboard as a secondary way to run workflows. [Dashboard setup](../../GETTING-STARTED.md#optional-dashboard)

## Name and terminology

- Use **AI Staff HQ** in the wordmark, headings, captions, and ordinary prose. Use **AI-Staff-HQ** for the existing repository name and exact paths. Keep `ai-staff` and specialist slugs exact in commands.
- A **specialist** is a reusable set of role instructions with a defined scope. Introduce the term alongside a job someone recognizes. Keep **staff** in the brand name and roster language. Use **AI specialist** in explanatory copy.
- A **saved conversation** is a conversation retained on disk when saving is enabled. **Resume** means reopening that specialist conversation. Use **Planning Swarm** for the named workflow and **planning workflow** as its plain-language description.
- **Local** describes the tool's execution and enabled session storage. State the model-provider boundary in the same copy block when introducing local operation to a new audience.
- The category descriptor should travel with the wordmark in first mentions. It helps readers place the project without reading a feature list.

## Claim guide

| Ready to use | Evidence needed to go further |
| --- | --- |
| “A local, single-user toolkit for reusable AI specialists.” | A live provider run would establish that a specific model path works at the time of the demonstration. |
| “Resume the latest saved conversation with the same specialist.” | Describe the model's bounded history when explaining longer sessions. Confirm recovery in the illustrated setup before publishing a recorded demo. |
| “Use Planning Swarm for briefs that need several kinds of work.” | A named, reviewed sample can show one plan's quality. The fixture harness checks planning contracts. Quantified quality or productivity claims need separate task evidence. [Fixture guide](../planning_swarm_evals.md) |
| “Model requests go to your configured provider.” | Claims about retention, security, compliance, and offline inference require evidence for the actual configuration and provider. [OpenRouter privacy policy](https://openrouter.ai/privacy/) |
| “Accepts an ordinary-language brief.” | Dictation can supply text through the operator's own tools. Native voice, platform compatibility, and assistive-technology claims need feature-specific verification. [Quickstart](../../GETTING-STARTED.md#start-and-resume-a-conversation) |
| “Read the quickstart” or “See how it works.” | A license or support commitment requires an explicit owner decision. No project license file was found in the tracked checkout at `5774d16`. [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) |

Keep roster counts in versioned documentation. The reviewed roster contains 12 active, 51 experimental, and five archived definitions. Feature banners age better when they explain which role to choose. Keep future features such as broad cross-project recall and searchable run history in roadmap material until the matching workflows can be demonstrated. [Current roster](../../config/specialist_roster.yaml) · [Roadmap](../../ROADMAP.md)

## Positioning example

> Give the work a place to come back to. AI Staff HQ is a local toolkit for working with reusable AI specialists. Start with one role, then return to the conversation when you're ready. If your brief needs several kinds of work, the Planning Swarm can help turn it into a plan. Chat and workflow requests use your configured model provider.

[Read the quickstart](../../GETTING-STARTED.md) · [See the competitive review and SWOT](02-swot.md)
