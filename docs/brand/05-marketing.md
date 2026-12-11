# Marketing and launch kit

Drafted 12 November 2026 for owner review. The campaign presents AI Staff HQ as a personal toolkit that others can read about and evaluate. Pricing, distribution terms, and ongoing support are owner decisions. All copy below is local working material.

## Campaign brief

| Decision | Direction |
| --- | --- |
| First audience | Terminal-comfortable solo makers who come back to their own writing, research, or software planning. |
| Problem | An interrupted task can leave its brief, decisions, and next move scattered across conversations. |
| Promise | Choose a reusable specialist and return to its saved conversation when you’re ready. |
| Creative idea | Give the work a place to come back to. |
| Proof | Show one writing task starting, pausing, and resuming. Show the actual commands and one concrete next step. |
| First action | Read the quickstart. |
| Experience to measure | Start a useful conversation, stop, resume it, and identify the next move. |

The first touch should be about resuming useful work. Mention the Planning Swarm in the second half of the page and in a follow-up explainer. Put setup requirements next to the quickstart link so readers can judge whether the toolkit fits their workflow. See [brand strategy](01-strategy.md) and [verbal identity](04-voice.md).

## Landing page copy

**Page title**

AI Staff HQ | Reusable AI specialists for work you return to

**Meta description**

Choose an AI specialist, save the conversation, and pick it up again. AI Staff HQ runs on your computer and uses your configured model provider.

**Hero heading**

Give the work a place to come back to.

**Hero body**

AI Staff HQ is a local toolkit for working with reusable AI specialists. Pick the role that fits your task. When you pause, you can return to the saved conversation with the same specialist.

**Primary button**

Read the quickstart

**Secondary link**

See how resume works

**Setup note**

Requires Python 3.12 or later, `uv`, and a supported model provider key. Chat and workflow requests go to your configured provider.

### Pick a specialist for the work in front of you

Use Copywriter to revise a draft, Software Architect to plan a change, or Quality Control Specialist to review a result against criteria. Start with one task and say what would make the answer useful.

### Return to your conversation

Leave when you’re done for now. With session saving enabled, use the same specialist and ask to resume its latest saved conversation.

```bash
uv run tools/activate.py copywriter
```

Enter `/exit` to leave. Run the following command to return.

```bash
uv run tools/activate.py copywriter --resume last
```

### Bring in more than one specialist when the work calls for it

Use the Planning Swarm when a brief needs several kinds of work or includes steps that depend on each other. Review the resulting plan, assumptions, and next steps before you use it.

### Common questions

**What runs on my computer?**

The toolkit and optional dashboard run locally. With session saving enabled, specialist transcripts are stored on your computer. Model requests go to your configured provider.

**Do I have to use the dashboard?**

You can start and resume a specialist conversation from the terminal. The dashboard is an optional local interface for supported workflows.

**Does the model see my entire saved transcript?**

The transcript keeps saved messages. The model receives a configured window of recent history. Include the detail you need when it falls outside that window.

**What should I try first?**

Choose Copywriter, share one short paragraph you want to revise, and ask for one next step. Pause and come back to see how the resume command fits your workflow.

**Closing button**

Read the quickstart

**Link targets for implementation**

Primary and closing actions go to the current [setup guide](../../GETTING-STARTED.md). The secondary action goes to [the start-and-resume section](../../GETTING-STARTED.md#start-and-resume-a-conversation). Any specialist directory link goes to [the role directory](../../docs/QUICK-REFERENCE.md). The workflow link goes to [the orchestration guide](../../docs/phase4.md). The repository remote in this checkout is [ryan258/AI-Staff-HQ](https://github.com/ryan258/AI-Staff-HQ). Verify public access and direct link destinations before distribution.

## GitHub profile and README copy

**About field**

A local toolkit for working with reusable AI specialists, resuming saved conversations, and running structured planning workflows.

**Suggested topics**

`ai-workflows`, `llm-workflows`, `personal-productivity`, `python`, `langgraph`, `cli`

**README introduction**

> AI Staff HQ is a local toolkit for working with reusable AI specialists. Start with one role and one task. When you pause, you can return to the saved conversation with the same specialist. If the brief needs several distinct contributions or has dependencies, use the Planning Swarm.
>
> Start with the quickstart. The toolkit runs on your computer. Chat and workflow requests go to your configured model provider.

**Repository social preview**

Use the [landscape launch graphic](assets/campaign/social-preview.png). Pair it with the About field above. Keep the headline and project name together in the central crop so the graphic still makes sense in a smaller preview.

## Announcement article

### A place to come back to your AI work

The next time you open a task you paused, try to find three things. What were you trying to do? What had you already decided? Where would you start now?

AI Staff HQ gives that work a place to live. It’s a local toolkit for working with reusable AI specialists. Each specialist has a defined role and guidance. Pick one that fits the task and tell it what you want to get done.

Try a small writing task with Copywriter. Give it a paragraph and ask for two revisions. Choose the one you want to keep working on, then leave with `/exit`. With session saving enabled, open the same specialist with `--resume last` and ask for the next edit. The quickstart has both commands.

For work with several distinct parts, there’s the Planning Swarm. A brief might need a market question answered, a technical decision made, and a plan you can check. Use the workflow to organize those contributions, then review the plan and its assumptions yourself.

The toolkit runs on your computer. Chat and workflow requests go to the model provider you configure. Saved conversations are stored locally when saving is enabled.

If you already work in a terminal, the first run is the easiest way to see if the approach fits. Read the quickstart and bring a small task you’ll want to return to.

## Short announcements

### LinkedIn

AI Staff HQ is a local toolkit for working with reusable AI specialists. The first thing to try is a small task you can pause and come back to.

Give Copywriter a paragraph. Ask for two revisions, choose one, and exit. When you’re ready, reopen Copywriter with `--resume last` to continue the saved conversation.

There’s a planning workflow for tasks that need more than one kind of input. The small writing example makes it easier to judge whether the basics fit your work.

The toolkit runs on your computer and sends model requests to the provider you configure. The quickstart shows the setup and both commands.

### Short social post

Pick a reusable AI specialist. Give it one task. Come back to the saved conversation when you’re ready. AI Staff HQ runs locally and sends model requests to your configured provider. Read the quickstart.

### Community discussion

**Title**

How do you resume an AI-assisted task after a break?

**Body**

AI Staff HQ is a personal toolkit for picking a reusable specialist and returning to a saved conversation. The first example is a small edit with Copywriter, then a return using the same specialist.

If you try the example, I’d like to know where you hesitated. Was it choosing a role, setting up the provider, finding the resume command, or figuring out what to do next? A sentence is enough. Please use a made-up task and keep credentials and private transcripts out of the thread.

### Opt-in email

**Subject**

A small way to try AI Staff HQ

**Preview text**

Start a writing task, take a break, and return to it.

**Body**

Hi,

AI Staff HQ is a local toolkit for working with reusable AI specialists. The quickest way to understand it is to give Copywriter one small task and come back to that conversation later.

The quickstart walks through setup, starting the specialist, and resuming the conversation. You’ll need Python 3.12 or later, `uv`, and a supported provider key. Model requests go to the provider you configure.

Read the quickstart if that fits how you work. Bring a paragraph you want to revise.

Ryan

## Art and placement

The still-life art evokes a place to put down work and find it again. Use the art beside the copy in the [local landing-page specimen](launch.html). Pair it with a real command or a labeled workflow illustration wherever readers need to understand how the tool works.

| Deliverable | Placement | Caption or alt text to adapt for the placement |
| --- | --- | --- |
| [Landscape launch graphic](assets/campaign/social-preview.png), 1200 × 630 | Repository preview, link preview, wide announcement | “AI Staff HQ. Give the work a place to come back to.” |
| [Square launch graphic](assets/campaign/social-square.png), 1080 × 1080 | Square feed post | “AI Staff HQ. Give the work a place to come back to.” |
| [Portrait launch graphic](assets/campaign/social-portrait.png), 1080 × 1350 | Portrait feed post | “AI Staff HQ. Give the work a place to come back to.” |
| [Demo title card](assets/campaign/demo-title.png), 1920 × 1080 | Opening card or preview for the resume demonstration | Match the card’s title in the transcript and the media player’s accessible label. |
| [Illustrated workflow](assets/campaign/illustrated-workflow.png), 1600 × 900 | Product overview, article, or slide with the start-and-resume sequence | “Start with Copywriter, choose the next step, exit, and resume the latest saved conversation.” Keep the full commands and provider disclosure in the surrounding text. |
| [Square avatar](assets/marks/avatar-512.png), 512 × 512 | Repository profile, press-kit avatar | “AI Staff HQ.” Use empty alt text if the same name already labels the adjacent control. |
| [Project one-sheet](one-sheet.pdf) | Downloadable overview for a reader or press contact | Link it as “AI Staff HQ project overview (PDF).” Provide the facts on the page as well. |

Use the campaign line as selectable text in post copy or captions. Image alt text should carry words visible only in the image. Where a nearby headline already carries those words and the art is decorative, use empty alt text. Use a visible caption for each demonstration so it stays legible when a preview is cropped.

## Media fact sheet

| Item | Detail |
| --- | --- |
| Name | AI Staff HQ |
| Creator | Ryan Lee Johnson |
| Category | Local toolkit for working with reusable AI specialists |
| Use case | Start with a role suited to a task, then return to its saved conversation. |
| First workflow to demonstrate | Copywriter start, `/exit`, and `--resume last` with session saving enabled. |
| Optional planning workflow | Planning Swarm, a CLI workflow for a brief with distinct contributions or dependencies. |
| Interfaces | Terminal CLI and optional local Streamlit dashboard for supported workflows. |
| Requirements | Python 3.12 or later, `uv`, and an applicable external model provider key for chat and workflow calls. |
| Data boundary | Saved specialist transcripts are local when enabled. The configured external provider receives model requests. |
| Specialist library | 12 active definitions and 68 total in the reviewed checkout on 12 November 2026. Recount before sending. |
| Distribution | Link to the reviewed quickstart and repository when access and terms have been confirmed by the owner. |
| Media materials | Supply the primary logo, square mark, landscape preview graphic, caption and alt text, and the clearly labeled workflow illustration. |
| Attribution | “AI Staff HQ, a personal project by Ryan Lee Johnson.” |

Source references for factual edits are [README](../../README.md), [setup](../../GETTING-STARTED.md), [model control](../../MODEL_CONTROL.md), [roster](../../config/specialist_roster.yaml), and [workflows](../../docs/phase4.md). Use an owner-approved contact and byline for any press pitch.

## Demo storyboard and transcript

The [first Copywriter demo](launch.html#demo) uses a captured live session. The launch page has the video, the actual exchange, and the start and resume commands. The storyboard below remains a recording template.

The [second demo](launch.html#planning-swarm-demo) reruns the original repair-table brief verbatim, then gives the resulting plan to Planning Swarm for review and editing. The [walkthrough](planning-swarm.html) shows the brief, specialist replies, and [final plan under 200 words](planning-swarm.html#plan), including the verified schedule, no-show-only waitlist rule, and item-only visitor notice.

Target length 55 to 75 seconds. Use large command text, captions, and a spoken description of the relevant changes. Show only purpose-built sample content. For a recorded run, confirm session saving is enabled. Start a fresh demo session and keep it as Copywriter’s most recent session so `--resume last` opens the right conversation. Capture and review any outputs before editing them into the demo.

| Time | Picture | Narration and captions |
| --- | --- | --- |
| 0–8 s | Project name, then a short sample paragraph. | “Here’s a small writing task I want to come back to. I’ll open Copywriter in AI Staff HQ.” |
| 8–24 s | `uv run tools/activate.py copywriter`, then the sample request below. | “The specialist already has writing guidance. I give it the job and a paragraph to work on.” |
| 24–38 s | Two draft options in readable text. Enter the sample decision, then `/exit`. | “I choose one direction and leave a next step before closing the conversation.” |
| 38–55 s | `uv run tools/activate.py copywriter --resume last`. Show the reported resume state. | “When I return, I open Copywriter’s latest saved conversation and ask for the next edit.” |
| 55–70 s | One resulting line, then a quickstart card. | “Start with one small task. The quickstart shows both commands. AI Staff HQ runs locally and uses your configured model provider for replies.” |

**Sample request**

> Give me two short versions of this paragraph. Keep the tone plain and keep the detail about Saturday. “The repair table is open Saturday morning. Bring a small item you can carry and tell us what you’ve already tried.”

**Sample decision**

> Keep the version that opens with Saturday. Next time, add a sentence asking people to bring any loose pieces in a bag.

**Sample return prompt**

> Continue from my decision and write the next sentence.

Label a designed depiction “Illustrated workflow.” For a recorded run, replace sample output with the verified capture and say what was done. Keep tokens, keys, personal paths, and unrelated sessions outside the frame. Use the table as the accessible transcript alongside the video, with the actual recorded wording when it changes.

## Rollout and measurement

| Phase | Placement | Material | What to learn |
| --- | --- | --- | --- |
| Prepare | Local review | Quickstart, campaign copy, one start-and-resume demonstration, preview art and its alt text. | Does each claim match the working path? Can a reader follow it from setup through return? |
| Introduce | Owner-approved repository and one chosen channel | About copy, social preview, announcement article or short post. | Can a new reader describe the toolkit in one sentence and find the quickstart? |
| Demonstrate | Owner-approved article, README, or community thread | Captioned demo or illustrated walkthrough, plus both commands. | Can the reader start and resume a useful task without additional instructions? |
| Deepen | Follow-up note | One Planning Swarm brief and one clearly labeled plan, with the review step shown. | Can a reader identify a task that benefits from several contributions? |
| Revise | Local decision note | Document the top friction point, the change made, and the next useful observation. | Did the change help someone reach the next step? |

For an initial review, invite three to five willing readers if convenient. Record opt-in, task chosen, whether each step was reached, any help needed, and the point of confusion. Use counts such as “3 of 5 reached a resumed conversation” with the sample and context named. Ask each reader “What would you do next?” after the resume step. Collect their answer and any observed friction with permission. Record summary notes locally and leave transcripts with the reader.

Track quickstart visits only if an existing owner-approved channel supplies the count. Treat visits as reach and completed return attempts as activation evidence. Compare against the first observed baseline before setting any numeric target. Keep product telemetry, subscriber collection, and paid promotion outside the initial campaign plan.

### Review before distribution

1. Confirm the name, copy, intended audience, and destination with the owner.
2. Confirm public access, licensing and usage terms, and the approved contact if those appear in the material.
3. Verify requirements, provider disclosure, the exact resume command, and any roster count against the release being described.
4. Review demo labels, captions, reading order, text size, image alt text, and previews at the actual placements.
5. Give the owner the final copy, linked destination, asset, and any open claim for a single review pass.
