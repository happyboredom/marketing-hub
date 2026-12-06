# Marketing workspace

Staging and planning area for marketing work, from first insight to measured results. Work happens here; the brand's blog, site, email platform and so on are the channels it publishes to. Nothing here publishes by itself.

**This repo is a brand-neutral template.** One copy per brand or client; see `SETUP.md`. Everything brand-specific (voice, messaging, approvers, destinations, compliance) lives in `brand/`; the process, stages, and channel specs are shared.

## How it works

A **project** (campaign, content series, one-off, experiment) is a folder `<slug>/` that moves through numbered stage folders. **The folder it sits in is its status.** Each stage has an owner role and exit criteria; a project moves only when that stage's approver signs off.

```
01-research  →  02-strategy  →  03-planning  →  04-brief  →  05-production
   insight        objectives,       channels,       hand-off       copy, design,
                  audience,         calendar,       to creative    assets, blog
                  messaging         KPIs, budget

→  06-review  →  07-scheduled  →  08-live  →  09-analysis
    editorial,     approved,         shipped      results vs. KPIs,
    brand, legal,  queued, tracking                learnings → 01-research
    sign-off       verified
```

| Stage | Owner role | Produces |
|---|---|---|
| 01-research | Analyst | `research.md` |
| 02-strategy | Strategist / Head of Marketing | `strategy.md` |
| 03-planning | Program manager | `plan.md` |
| 04-brief | Program manager → Creative lead | `brief.md` |
| 05-production | Creators | `assets/<channel>/` |
| 06-review | Editor, brand, legal, approver | `review.md` |
| 07-scheduled | Program manager / ops | launch checklist done |
| 08-live | Channel owners | `launch-log.md` |
| 09-analysis | Analyst | `results.md` |

Each stage folder has a `README.md` (owner, inputs, outputs, exit checklist) and a `CLAUDE.md` (what Claude may and must not do there). One person can hold several roles; the gates still apply.

Projects accumulate artifacts as they move, so by `09-analysis/` a project folder holds the whole story:

```
<slug>/
  PROJECT.md  research.md  strategy.md  plan.md  brief.md
  assets/<channel>/  review.md  launch-log.md  results.md
```

Read `brand/` before drafting anything. Start a project with `templates/project/` (copy into `01-research/<slug>/`). Add each stage's file from the templates as it begins.

## Moving projects

`git mv NN-stage/<slug> NN+1-stage/<slug>` after approval, and log the move in `PROJECT.md`. Going backward is normal (e.g. review → production); note why.

## Channels

Blog, website, landing page, email and in-product each have a folder in `channels/` with the asset spec, owner/approvers, QA checklist, tracking convention, and Claude rules. Plans pick channels; production builds each channel's asset under `<slug>/assets/<channel>/`; review and scheduling use that channel's checklist. See `channels/README.md`.

### Blog publishing

The blog is the only channel with a scripted publish, and only for brands whose blog uses the edition format. Put the edition in `<slug>/assets/blog/` in the blog's edition format (`channels/blog/edition-template/`). At `07-scheduled`, `scripts/promote.sh <slug> <blog-checkout>` copies it into a local blog checkout (dry run unless `--apply`; never commits; refuses anything not in `07-scheduled/`). Commit and merge in the blog repo, then move the project to `08-live`.

## Dashboard

`python3 scripts/dashboard.py` builds a self-contained HTML overview: where every project sits in the pipeline, and a year/month history of what moved, launched and was approved. Pass several hub checkouts to get one portfolio view across brands. See `dashboard/README.md`.

## Other

- `brand/` – this brand's voice, messaging, approvers, destinations, compliance
- `channels/` – per-channel specs, QA, rules (shared defaults; tune per brand)
- `SETUP.md` – creating a new brand hub from this template, and pulling in process updates
- `monthly/` – legacy 2023 email-newsletter JSON from the original brand; separate from this workflow. Delete it in new brand hubs.
- See `CLAUDE.md` for working rules.
