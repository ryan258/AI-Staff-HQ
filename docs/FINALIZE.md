# Release and Public Rollout Checklist

Use this checklist before sharing an updated snapshot of AI Staff HQ publicly.
The current positioning, visual identity, and launch copy live in the
[brand and marketing kit](brand/README.md) (superseding the earlier March 2026
drafts in `meta/`).

## 1. Confirm Owner Decisions First

Review [SWOT priority actions](brand/02-swot.md#priority-actions) and the
[distribution checklist](brand/05-marketing.md#review-before-distribution):

- Confirm public repository visibility, intended destination links, and approved
  byline or contact details.
- Decide whether to add a tracked `LICENSE` file and clarify any reuse terms for
  code, specialist YAML definitions, and `docs/brand/` assets (see
  [CONTRIBUTING.md](CONTRIBUTING.md)).
- Keep expectations proportional to a personal, single-user project with no
  external support SLA.

## 2. Align GitHub Repository Metadata

From [Marketing and launch kit — GitHub profile and README copy](brand/05-marketing.md#github-profile-and-readme-copy):

- **About description:**
  `A local toolkit for working with reusable AI specialists, resuming saved conversations, and running structured planning workflows.`
- **Topics:**
  `ai-workflows`, `llm-workflows`, `personal-productivity`, `python`, `langgraph`, `cli`
- **Social preview image:**
  Upload [`docs/brand/assets/campaign/social-preview.png`](brand/assets/campaign/social-preview.png) (`1200 × 630`).

## 3. Review Launch and Demo Materials

- **Local HTML specimens:** Open [`docs/brand/index.html`](brand/index.html),
  [`docs/brand/launch.html`](brand/launch.html), and
  [`docs/brand/planning-swarm.html`](brand/planning-swarm.html) to verify copy,
  captions, and replay videos.
- **Handout PDF:** Check [`docs/brand/one-sheet.pdf`](brand/one-sheet.pdf) if
  distributing a printable overview.
- **Channel copy:** Adapt announcement, social, community, or email drafts from
  [`docs/brand/05-marketing.md`](brand/05-marketing.md). Keep the setup
  prerequisites (`Python 3.12+`, `uv`, provider key) and external model-provider
  disclosure adjacent to any quickstart invitation.
- **Privacy check:** Ensure no API keys, `.env` contents, personal home paths,
  or private `~/.ai-staff-hq/sessions/` transcripts appear in shared captures.

## 4. Run Pre-Release Verification

Run these deterministic local checks from the repository root:

```bash
# Validate all specialist YAML definitions against the schema and roster
uv run tools/validate_specialist.py

# Replay deterministic Planning Swarm parsing and routing fixtures
uv run workflows/planning_swarm_eval.py
```

Confirm roster counts (`12 active`, `51 experimental`, `5 archived` in
[`config/specialist_roster.yaml`](../config/specialist_roster.yaml)) and exact
CLI commands match [`README.md`](../README.md) and
[`GETTING-STARTED.md`](../GETTING-STARTED.md).

## 5. Tag and Push Only When Ready

After reviewing `git status` and `git log`, push or tag a release only as an
explicit owner action using the version in [`pyproject.toml`](../pyproject.toml).
