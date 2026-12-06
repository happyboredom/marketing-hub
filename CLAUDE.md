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
- Draft date is the intended publish date (`YYYY-MM-DD`); promotion names the blog file `<date>-<slug>.md`.
- One idea per file in `ideas/`, named `YYYY-MM-DD-short-name.md`, unless using `ideas/inbox.md`.
- Mark a draft `ready: true` in `edition.md` only after the user signs off.
