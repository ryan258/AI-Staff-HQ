# Verbal identity

## The words to use first

| Use | Copy |
| --- | --- |
| Display name | AI Staff HQ |
| Category | Local toolkit for working with reusable AI specialists |
| Brand line | Give the work a place to come back to. |
| One sentence | AI Staff HQ is a local toolkit for choosing an AI specialist, saving the conversation, and picking it up again later. |
| Short description | Start with a specialist that fits your task. Return to the saved conversation when you’re ready. Use the Planning Swarm for work that needs several distinct contributions or has steps that depend on each other. |
| First call to action | Read the quickstart |
| Secondary call to action | See how resume works |

Pair the brand line with the category on first contact. Use the one-sentence description by itself in places with limited space. Keep the provider boundary beside a setup or trial invitation. **The toolkit runs on your computer. Chat and workflow requests go to your configured model provider.**

## Naming

- Write **AI Staff HQ** in prose, headings, image descriptions, captions, and press materials. Keep **AI-Staff-HQ** in repository names, URLs, and directory instructions. Keep `ai-staff-hq` in technical identifiers that use it.
- Use **specialist** for a reusable role with task-specific guidance. Give the name and its job together the first time, such as “Copywriter helps draft and revise writing.” Use the literal slug `copywriter` in commands and configuration.
- Use **Planning Swarm** for the named planning workflow. Explain what it does on first mention, then use the name. Use **workflow** for the general concept and **agent** in technical discussions about the runtime.
- Use **saved conversation** for the record the user can return to. Use **transcript** for the locally saved messages and **recent context** for what the model receives. Keep **log** for the corresponding diagnostic or run log.
- **HQ** belongs to the name. The working vocabulary is role, task, conversation, draft, review, and next step. Avoid making individual AI roles sound like employees or licensed experts. Use “your” for the user's work and decisions.
- The proposed line and positioning are for this project. An author signature such as “A personal project by Ryan Lee Johnson” is enough when attribution is needed.

## Voice and tone

| Trait | How to write it | Example |
| --- | --- | --- |
| Warm | Respect the reader's pace. Make pausing and returning feel normal. | “You can leave the chat when you’re done for now. Open the same specialist to return to it.” |
| Candid | Say where work runs, what setup takes, and what can fail. | “You’ll need Python, `uv`, and a supported provider key to send your first request.” |
| Practical | Lead with the job and give the next action. | “Choose Copywriter to revise a draft. Ask for the first paragraph.” |
| Specific | Name what gets saved and what the model sees. | “Saved sessions retain the transcript. The model receives a configured recent-history window.” |
| Calm | Report the state and one next move. | “The request failed. Check your provider configuration and try again.” |

Use a warm practitioner voice for framing and a direct instruction voice for procedures. A personal anecdote belongs in the owner’s own account and needs the owner’s approval. Use sentence case, plain punctuation, and short paragraphs. Write commands as selectable text. Keep important meaning in labels and captions alongside icons and colors. Use distinctive link labels such as “Set up AI Staff HQ” or “Read the Planning Swarm guide.”

## Message hierarchy

| Reader question | Lead message | Proof to show |
| --- | --- | --- |
| How do I begin? | Pick the role that fits the task. | The Copywriter command and one small request. |
| What happens if I stop? | You can return to a locally saved conversation. | The same specialist’s `--resume last` command, with session saving enabled. |
| When do I use several specialists? | Use a structured planning workflow when the work needs distinct contributions or dependencies. | One example brief and a clearly labeled sample result. |
| What goes where? | The toolkit runs locally and the configured provider processes model requests. | A setup note and the local session directory. |
| Who is this for? | A person who can use a terminal and wants a repeatable way to work on their own projects. | The quickstart shows requirements and the first task upfront. |

Public copy starts with the work and a concrete action. Technical copy adds the relevant role, command, and state. Leave roster totals in dated fact sheets or specialist references, where they can be checked before reuse.

## Product microcopy

Use these draft labels for future surfaces and campaign mockups. Match every status to the condition the implementation has actually observed.

| Moment | Label or text | Follow-up when needed |
| --- | --- | --- |
| Starting point | Choose a specialist | “Pick the kind of help you need for this task.” |
| Writing specialist | Copywriter | “Draft or revise writing.” |
| New session | Start a conversation | “Describe the outcome you want and share the context the specialist needs.” |
| Returning | Resume last conversation | “Open the latest saved conversation for this specialist.” |
| Saved | Conversation saved | “Use the same specialist name to resume.” |
| Saving disabled | Session saving is off | “Keep any text you want to use later.” |
| No previous session | No saved conversation for this specialist. Starting a new one. | Show the specialist's name and the new state. |
| Running | Waiting for a reply | Keep cancel behavior aligned with the actual surface. |
| Cancelled | Reply cancelled | Show the last confirmed saved state if available. |
| Provider missing | Add a supported model provider key | “Follow the setup guide to configure a key in your local environment.” |
| Provider error | The request failed | Include the useful error detail after redaction, then offer the documented recovery step. |
| Successful workflow | Planning run completed | “Review the plan and its assumptions before using it.” |
| Blocked workflow | Planning run blocked | Name the approval or missing input needed. |
| Failed workflow | Planning run failed | Say which step failed and identify available partial output. |
| Clearing context | Start a fresh conversation | Describe how the action affects the active conversation. Avoid implying that it deletes saved files. |

Use present tense for an available action, past tense for an observed result, and an explicit instruction for recovery. Show a saved or completed state only when the underlying operation reports it.

## Claim language

| Preferred wording | Keep out of customer-facing copy until supported |
| --- | --- |
| “Runs on your computer. Model requests go to your configured provider.” | “Fully offline,” “everything stays on your machine,” “completely private.” |
| “Resume a saved conversation with the same specialist.” | “Remembers everything,” “permanent memory,” “pick up every workflow where it stopped.” |
| “Start with one specialist. Add a planning workflow when the task needs several distinct contributions.” | “Autonomous workforce,” “replaces a team,” “handles the whole project.” |
| “Review the output before relying on it.” | “Expert-certified,” “guaranteed correct,” “production-ready results.” |
| “Designed to make it easier to return to your work.” | Quantified time savings, broad accessibility conformance, invented testimonials, or claims about actual user outcomes. |
| “Read the repository and quickstart,” when the chosen destination is accessible. | “Open source,” “free forever,” a support guarantee, or an unrestricted reuse promise without owner-confirmed terms. |

Use [strategy](01-strategy.md) for positioning and [the campaign kit](05-marketing.md) for copy by channel. Check implementation claims against [the README](../../README.md), [setup guide](../../GETTING-STARTED.md), and [provider configuration](../../MODEL_CONTROL.md).
