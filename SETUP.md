# Setting up a brand hub

This repo is the shared process. Each brand/client gets its own copy.

## Create a new brand hub
1. On GitHub: **Use this template → Create a new repository** (private) named `<brand>-marketing-hub`. Or copy locally and `git init`.
2. Delete any `channels/<x>/` the brand doesn't use.
3. Open the new repo in Claude Code and say "onboard this brand" (or `/onboard-brand`). The agent interviews you through `ONBOARDING.md` and fills in `brand/` and `channels/`; progress is ticked in `brand/README.md` so you can stop and resume.
4. (Part of onboarding.) If the brand needs publish/export scripts, put them in `scripts/brand/` and have them refuse anything not in `07-scheduled/`.
5. Add the hub to the portfolio list (see `dashboard/README.md`). Record the template version in `brand/brand.md`.
6. Start the first project from `templates/project/`.

## Keep the process in sync
A repo made from a template shares no git history with it, so `git merge` won't work. Update by applying the template's diff since the version recorded in `brand/brand.md`:
```
git remote add process <template-repo-url>      # once
git fetch process
git diff <recorded-sha> process/main -- . ':!brand' ':!channels' ':!scripts/brand' ':!.git' | git apply -3
```
Review, commit, then update the recorded version. Changes to `channels/*` are published as notes in the template; port them by hand since each brand has tuned its own. Don't put brand specifics in process files (stage folders, `scripts/` except `scripts/brand/`, `templates/`, `dashboard/`, `ONBOARDING.md`); put them in `brand/`, `channels/` or `scripts/brand/`.

## Confidentiality
Hubs hold strategy, budgets and unreleased copy. Keep them private, with access per client. Generated dashboards contain project names across hubs: share them only with people who may see every brand included.
