# Stage 03 — Ready

Role: approved editions waiting to be published. **Frozen.**

## You may
- Run `scripts/promote.sh <slug> <blog-checkout>` as a **dry run** and report the output.
- Run it with `--apply` only when the user explicitly asks, and only against a blog checkout they name.
- Move a project back to `02-drafting/` if changes are needed.

## You must not
- Edit files in `03-ready/<slug>/`. To change something, move it back to `02-drafting/` first (and it will need re-review).
- Commit, push or open PRs in the blog repo unless the user explicitly asks.
- Move a project to `04-promoted/` before the blog change has merged and the user confirms.

## Gate to 04
Checklist is in `README.md`. After the user confirms the blog change is live: `git mv 03-ready/<slug> 04-promoted/<slug>`.
