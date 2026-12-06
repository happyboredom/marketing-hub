# CLAUDE.md

Staging and planning workspace for marketing work, strategy to execution. See `README.md` for the stages. Each stage folder has its own `README.md` (exit checklist) and `CLAUDE.md` (stage rules); read the one for the stage you're working in.

## First thing each session

If `brand/README.md` says `TEMPLATE — unfilled` or `ONBOARDING in progress`, this hub isn't set up yet. Tell the user, and offer to run the guided onboarding (`/onboard-brand`, or follow `ONBOARDING.md`) before other work. Offer once; if they say they're maintaining the template itself or want to skip, carry on.

## Rules

- **Read `brand/` before drafting.** Voice, messaging, approvers, destinations and compliance come from there. If it is still unfilled template text, say so and ask; never invent a brand's voice, claims or approvers.
- **One brand per repo.** Never copy content, names or data from another brand's hub into this one.
- **Do not modify the brand's blog/site repos** unless the user explicitly asks. Publishing is a deliberate step at `07-scheduled`.
- **Folder = status.** Never move a project forward on your own. Report the exit checklist pass/fail, ask the approver (the user), and only then `git mv`.
- **Never record an approval or sign-off a human hasn't given.** Don't approve your own work.
- Don't invent URLs, statistics, quotes, or metrics. Unverified items get `unverified` / `# TODO: verify` and block the gate.
- Build assets under `<slug>/assets/<channel>/` and follow that channel's `channels/<channel>/README.md` (spec, QA) and `CLAUDE.md` (rules). Assets must match the destination's required format (see `brand/brand.md`) so publishing is a copy.
- Multi-channel projects share one strategy and message hierarchy; adapt the message per channel, don't invent new ones.
- Don't edit projects in `07-scheduled/` or `08-live/`; send back to `05-production/` (and re-review) or log a correction in `launch-log.md`.
- No brand-specific scripts or formats in shared files. Brand helpers live in `scripts/brand/`, brand facts in `brand/`.
- `dashboard/out/` is generated and gitignored; don't commit it or hand-edit it.
- Don't create pull requests unless asked.

## Conventions

- Slugs: lowercase, hyphenated, stable (blog slugs become URLs).
- Keep `PROJECT.md` current: roles, and a dated log of every move and approval.
- Start new projects from `templates/project/`; channel assets from `channels/<channel>/template.md`.
