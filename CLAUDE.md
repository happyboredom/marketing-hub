# CLAUDE.md

This repo is the **staging and ideation area** for newsletters. Finished editions get promoted to the blog (`happyboredom/happyboredom.github.io`). See `README.md` for layout and workflow.

## Rules

- **Do not modify the blog repo** unless the user explicitly asks. Promotion is a deliberate, separate step.
- Drafts must match the blog's edition format exactly so promotion is a copy (blog docs: its `CLAUDE.md`, "Editions" section).
- Don't invent URLs, excerpts, or image links. If a link hasn't been verified, mark it `# TODO: verify` in the item YAML.
- `monthly/` is legacy email JSON; leave it alone unless asked.
- Don't create pull requests unless asked.

## Conventions

- Slugs: lowercase, hyphenated, stable (they become URLs).
- Folder = status. Stages: `01-ideas` → `02-drafting` → `03-ready` → `04-promoted`. Move projects with `git mv`, and only after the user approves that stage's gate (checklists in each stage's README). Never move a project forward on your own.
- Draft date is the intended publish date (`YYYY-MM-DD`); promotion names the blog file `<date>-<slug>.md`.
- Each project is a folder `<slug>/` in its stage; ideas start as `01-ideas/<slug>/notes.md`.
- Start drafts from `templates/edition/`.
- Don't edit projects in `03-ready/`; move back to `02-drafting/` first.
