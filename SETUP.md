# Setting up a brand hub

This repo is the shared process. Each brand/client gets its own copy.

## Create a new brand hub
1. On GitHub: **Use this template → Create a new repository** (private) named `<brand>-marketing-hub`. Or copy locally and `git init`.
2. Delete the legacy `monthly/` folder, and any `channels/<x>/` the brand doesn't use.
3. Fill in `brand/` (start with `brand.md`: name, approvers, destinations). Remove the "TEMPLATE — unfilled" line in `brand/README.md` when done.
4. Set real lead times and QA specifics in each used `channels/<x>/README.md`.
5. Add the hub to the portfolio list (see `dashboard/README.md`).
6. Start the first project from `templates/project/`.

## Keep the process in sync
The template improves over time; brand hubs don't update themselves.
- One-time: `git remote add process <template-repo-url>`
- To update: `git fetch process && git merge process/main` (or cherry-pick).
- Conflicts should only appear in files a brand customized (`channels/*`, `brand/*`). Keep the brand's version of those and take process changes everywhere else.
- Don't put brand specifics in process files (stage folders, `scripts/`, `templates/`, `dashboard/`); put them in `brand/` or `channels/`.

## Confidentiality
Hubs hold strategy, budgets and unreleased copy. Keep them private, with access per client. Generated dashboards contain project names across hubs: share them only with people who may see every brand included.
