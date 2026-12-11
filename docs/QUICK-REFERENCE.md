# Quick Help Guide

## The 5-Second Cheat Sheet

| I need help with… | Talk to this person first |
|-----------------|------------|
| Managing a big project with lots of people | Chief of Staff |
| Fun ideas and big plans | Creative Strategist |
| Building my brand's look and feel | Brand Builder |
| Finding out what people want to buy | Market Analyst |
| Reading numbers and charts | Data Analyst |
| Writing words that make people buy | Copywriter |
| Getting famous online | Social Media Strategist, SEO Specialist |
| Building big computer systems | Software Architect |
| Making my computer work for me | Automation Specialist, Toolmaker |
| Being healthy and building good habits | Health Coach, Habit Architect |
| Business rules and money | Business Lawyer, Tax Strategist |

> Start with one specialist when it can do the job. Use the Chief of Staff or a
> workflow when distinct contributions or task dependencies need coordination.

## ⭐ The Active Roster (Start Here)

These 12 specialists are available in the **default active roster**. The Planning
Swarm selects from this roster; it does not need every specialist for every task.
The list lives in `config/specialist_roster.yaml`.

| Helper | Group |
|--------|-------|
| Chief of Staff | Planners |
| Market Analyst | Planners |
| Creative Strategist | Planners |
| Brand Builder | Planners |
| Data Analyst | Planners |
| Academic Researcher | Planners |
| Scenario Planner | Planners |
| Copywriter | Makers |
| Software Architect | Techies |
| Automation Specialist | Techies |
| Productivity Architect | Techies |
| Quality Control Specialist | Techies |

The remaining 56 definitions are split into **51 experimental** (opt-in) and **5 archived** (preserved for reference). List them from the CLI:

```bash
uv run tools/activate.py --list --tier experimental
uv run tools/activate.py --list --tier archived
```

## 🏢 Your Whole Team: 68 Specialists (12 active + 51 experimental + 5 archived)

### 🎯 The Boss
**Chief of Staff** - Helps you run big projects and tells the other helpers what to do.

### 🟦 The Planners (13 helpers)
Smart helpers who do research and tell you what to do next.

| Helper | Use When | File location |
|------------|----------|------|
| **Market Analyst** | Finding out what people are buying | `staff/strategy/market-analyst.yaml` |
| **Creative Strategist** | Planning fun advertising | `staff/strategy/creative-strategist.yaml` |
| **Brand Builder** | Making your brand look great | `staff/strategy/brand-builder.yaml` |
| **Data Analyst** | Looking at numbers and charts | `staff/strategy/data-analyst.yaml` |
| **Trend Forecaster** | Guessing what will be cool tomorrow | `staff/strategy/trend-forecaster.yaml` |
| **Academic Researcher** | Reading big smart books | `staff/strategy/academic-researcher.yaml` |
| **Learning Scientist** | Teaching people how to learn | `staff/strategy/learning-scientist.yaml` |
| **Ethicist** | Figuring out what is right and wrong | `staff/strategy/ethicist.yaml` |
| **Alchemist** | Mixing crazy ideas together | `staff/strategy/alchemist.yaml` |
| **Cartographer Invisible** _(archived)_ | Finding things no one else sees | `staff/strategy/cartographer-invisible.yaml` |
| **Etymologist Decay** _(archived)_ | Looking at how words change | `staff/strategy/etymologist-decay.yaml` |
| **Scenario Planner** | Guessing the future | `staff/strategy/scenario-planner.yaml` |

### 🎨 The Makers (15 helpers)
Artsy helpers who draw, write, and tell stories.

| Helper | Use When | File location |
|------------|----------|------|
| **Art Director** | Deciding how things should look | `staff/producers/art-director.yaml` |
| **Copywriter** | Writing words that sell | `staff/producers/copywriter.yaml` |
| **Narrative Designer** | Building long, fun stories | `staff/producers/narrative-designer.yaml` |
| **Community Manager** | Talking to your fans | `staff/producers/community-manager.yaml` |
| **Event Planner** | Throwing a big party | `staff/producers/event-planner.yaml` |
| **Beta Reader** | Reading your book before anyone else | `staff/producers/beta-reader.yaml` |
| **Creative Writer** | Writing fake stories (fiction) | `staff/producers/creative-writer.yaml` |
| **Dialect Coach** | Making characters sound real | `staff/producers/dialect-coach.yaml` |
| **Dream Navigator** | Looking at weird dreams | `staff/producers/dream-navigator.yaml` |
| **Forensic Consultant** | Writing scary crime stories safely | `staff/producers/forensic-consultant.yaml` |
| **Mirror Maker** | Looking at things backwards | `staff/producers/mirror-maker.yaml` |
| **Mythologist** | Telling old legends | `staff/producers/mythologist.yaml` |
| **Narrator** | Reading the story out loud | `staff/producers/narrator.yaml` |
| **Symbolist** | Finding hidden messages | `staff/producers/symbolist.yaml` |
| **Translator Silence** | Understanding what people DON'T say | `staff/producers/translator-silence.yaml` |

### 💰 The Sellers (10 helpers)
Helpers who know how to sell stuff and get you famous.

| Helper | Use When | File location |
|------------|----------|------|
| **Social Media Strategist** | Getting fans on social media | `staff/commerce/social-media-strategist.yaml` |
| **SEO Specialist** | Helping people find you on Google | `staff/commerce/seo-specialist.yaml` |
| **Conversion Optimizer** | Getting more people to click "buy" | `staff/commerce/conversion-optimizer.yaml` |
| **Customer Acquisition Specialist** | Finding brand new customers | `staff/commerce/customer-acquisition-specialist.yaml` |
| **Influencer Strategist** | Adding famous internet friends | `staff/commerce/influencer-strategist.yaml` |
| **Pricing Strategist** | Deciding how much to charge | `staff/commerce/pricing-strategist.yaml` |
| **Commercial Real Estate Analyst** | Buying big buildings | `staff/commerce/commercial-real-estate-analyst.yaml` |
| **Interior Designer** | Making rooms look pretty | `staff/commerce/interior-designer.yaml` |
| **Landscape Architect** | Making yards and parks look pretty | `staff/commerce/landscape-architect.yaml` |
| **Real Estate Investor** | Making money with houses | `staff/commerce/real-estate-investor.yaml` |

### ⚙️ The Techies (12 helpers)
Computer helpers who build machines and keep things safe.

| Helper | Use When | File location |
|------------|----------|------|
| **Automation Specialist** | Making robots do your boring chores | `staff/tech/automation-specialist.yaml` |
| **Prompt Engineer** | Writing better rules for AI | `staff/tech/prompt-engineer.yaml` |
| **Software Architect** | Planning big computer programs | `staff/tech/software-architect.yaml` |
| **Productivity Architect** | Making your work day faster | `staff/tech/productivity-architect.yaml` |
| **Toolmaker** | Building custom tools just for you | `staff/tech/toolmaker.yaml` |
| **Operations Manager** | Making sure everything runs smoothly | `staff/tech/operations-manager.yaml` |
| **Quality Control Specialist** | Checking for bugs and mistakes | `staff/tech/quality-control-specialist.yaml` |
| **Cybersecurity Specialist** | Keeping the hackers away | `staff/tech/cybersecurity-specialist.yaml` |
| **Supply Chain Coordinator** | Moving boxes from place to place | `staff/tech/supply-chain-coordinator.yaml` |
| **Handyman** | Fixing things that are broken | `staff/tech/handyman.yaml` |
| **Infinite Looper** _(archived)_ | Doing things over and over until perfect | `staff/tech/infinite-looper.yaml` |
| **Irony Detector** _(archived)_ | Finding sarcasm | `staff/tech/irony-detector.yaml` |

### 🌿 The Life Helpers (9 helpers)
Helpers to keep you healthy, happy, and calm.

| Helper | Use When | File location |
|------------|----------|------|
| **Habit Architect** | Building good daily habits | `staff/health-lifestyle/habit-architect.yaml` |
| **Cognitive Behavioral Therapist** | Helping you feel better | `staff/health-lifestyle/cognitive-behavioral-therapist.yaml` |
| **Stoic Coach** | Staying tough when things are hard | `staff/health-lifestyle/stoic-coach.yaml` |
| **Health Coach** | Eating right and exercising | `staff/health-lifestyle/health-coach.yaml` |
| **Meditation Instructor** | Sitting quietly and breathing | `staff/health-lifestyle/meditation-instructor.yaml` |
| **Active Imagination Guide** | Looking deep inside your mind | `staff/health-lifestyle/active-imagination-guide.yaml` |
| **Humanist** | Becoming the best person you can be | `staff/health-lifestyle/humanist.yaml` |
| **Shadow Worker** | Looking at the dark parts of your mind | `staff/health-lifestyle/shadow-worker.yaml` |
| **Xenobiologist** _(archived)_ | Thinking exactly like an alien | `staff/health-lifestyle/xenobiologist.yaml` |

### 📚 The Smart Folks (8 helpers)
Helpers who studied hard in law and money school.

| Helper | Use When | File location |
|------------|----------|------|
| **Business Lawyer** | Looking at rules and contracts | `staff/knowledge/business-lawyer.yaml` |
| **Tax Strategist** | Planning your annoying taxes | `staff/knowledge/tax-strategist.yaml` |
| **Investment Advisor** | Saving your money wisely | `staff/knowledge/investment-advisor.yaml` |
| **Financial Therapist** | Fixing how you feel about money | `staff/knowledge/financial-therapist.yaml` |
| **Antiquarian** | Finding very old objects | `staff/knowledge/antiquarian.yaml` |
| **Archivist Silence** | Finding secrets people lost | `staff/knowledge/archivist-silence.yaml` |
| **Librarian Babel** | Finding exactly the right book | `staff/knowledge/librarian-babel.yaml` |
| **Local Historian** | Learning about your hometown | `staff/knowledge/local-historian.yaml` |

### 🟪 The Shapeshifter (1 helper)
A magic helper who can become anyone.

| Helper | Use When | File location |
|------------|----------|------|
| **Morphling** | Any weird job that doesn't fit the others | `staff/meta/morphling.yaml` |

## How to Work Together

### Trick 1: Just Ask One Helper
**When:** A very simple chore.
```
You → Helper → Done
```
**Example:** "Copywriter, write an email to my boss."

### Trick 2: The Boss Handles It
**When:** The job is big and needs three or four helpers.
```
You → Chief of Staff → Many Helpers → Finished Big Project
```
**Example:** "Chief of Staff, build a whole new company using the Planners and the Makers."

### Trick 3: Passing Notes
**When:** One helper needs to finish before the next one can start.
```
You → Helper 1 → Helper 2 → Done
```
**Example:** Market Analyst does research → Creative thinks of idea → Copywriter writes it down.

### Trick 4: Try, Try Again
**When:** The work isn't perfect yet.
```
Helper → Bad Draft → You Complain → Helper → Better Draft → Repeat
```
**Example:** Brand Builder draws a logo → You say "make it blue" → They fix it.

### Trick 5: Step-by-Step Forms
**When:** Doing a huge project using our proven forms.
```
You → Chief of Staff → Fill in Blank Form → Helpers → Check Errors → Done
```

## Give a useful task

### Use the local CLI

The CLI loads the selected specialist's instructions automatically:

```bash
uv run tools/activate.py copywriter -q "Draft three titles for my personal essay. Keep each under eight words."
```

For a saved conversation, include the same specialist when resuming:

```bash
uv run tools/activate.py copywriter --resume last
```

### Use another chat tool

Provide the specialist's YAML definition once as context, then state the task
naturally. No activation phrase is required. The external tool controls its own
persistence and tool access; pasting a definition does not run this repository's
workflows.

### Include only what the task needs

- Intended outcome: what should this help you do?
- Essential context: source material, constraints, or saved decisions.
- Useful output: a draft, comparison, next action, or other concrete result.

For example: "Use these notes to draft a short project update. Separate completed
work from uncertainty and end with one next step." Dictation and ordinary
language are fine.

## Picking the Right Blank Form

| I Want To... | File I Should Copy |
|------|-------------------|
| Plan a fast project | `templates/project/project-brief-simple.md` |
| Plan a huge project | `templates/project/project-brief-comprehensive.md` |
| Build a new helper | `templates/persona/new-staff-member-template.md` |

## ⚠️ Bad Rules to Avoid

- **Adding specialists without a distinct job.**
  _Fix:_ Start with one. Add another when its contribution or review is useful.
- **Assuming missing context is available.**
  _Fix:_ Provide the relevant notes or resume the saved specialist conversation.
- **Using every helper at once.**
  _Fix:_ Keep the team as small as the task allows.
- **Treating blank forms like homework.**
  _Fix:_ Delete any questions on the form that you don't care about! They are there to help, not to punish you.

## 🎯 Pro Tricks

1. **Chain helpers together:** Market Analyst → Creative Strategist → Copywriter
2. **Be the boss:** Tell the Chief of Staff "Check the work and make sure there are no typos before you give it to me."
3. **Mash them up:** Use the Habit Builder and the Computer Techie to build a robot that forces you to exercise.
4. **Reuse saved work:** Resume the relevant conversation or provide the specific notes to use.
