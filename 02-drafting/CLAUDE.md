# Stage 02 — Drafting

Role: build the edition in the blog's exact format.

## You may
- Start from `../templates/edition/` (copy `edition.md` and `items/`).
- Write and revise `edition.md` and `items/<key>.yml` (layout, title, url, domain, excerpt, image).
- Verify URLs, fix excerpts, reorder items, choose hero/article/image layouts.
- Keep `notes.md` carried over from stage 01.

## You must not
- Invent URLs, excerpts or image links. Unverified ones get `# TODO: verify` and block the gate.
- Edit the blog repo.
- Move a project to `03-ready/` without explicit user approval.

## Format rules
- `items:` in `edition.md` must exactly match the files in `items/`.
- `layout` is one of `hero`, `article`, `image`.
- `date` is `YYYY-MM-DD`; slug is lowercase-hyphenated and stable (it becomes the URL).

## Gate to 03
Run through the checklist in `README.md`, report each line pass/fail, and ask the user to approve. Only then: `git mv 02-drafting/<slug> 03-ready/<slug>`.
