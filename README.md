# newsletters

Staging and ideation area for newsletters. Work happens here first; finished editions are **promoted** to the blog ([happyboredom.github.io](https://github.com/happyboredom/happyboredom.github.io)). Nothing here publishes anything by itself.

## Layout

| Path | Purpose |
|---|---|
| `ideas/` | Inbox. Loose topics, links, angles. One file per idea, or one running `inbox.md`. Low ceremony. |
| `drafts/<slug>/` | An edition in progress, in the blog's exact format (see below). |
| `drafts/_template/` | Copy this to start a new draft. |
| `promoted/` | Archive of drafts that have been copied to the blog. |
| `monthly/` | Existing email-newsletter JSON (2023). Untouched; separate from the blog workflow. |
| `scripts/promote.sh` | Copies a draft into a local checkout of the blog. Dry-run by default. |

## Workflow

1. **Capture** – drop anything interesting in `ideas/`. No format required.
2. **Shape** – when an idea has legs, copy `drafts/_template/` to `drafts/<slug>/`. Pick links, write excerpts, set the target date.
3. **Review** – iterate on the draft in this repo (branches/PRs here are fine). Set `ready: true` in `edition.md` when it's done.
4. **Promote** – run `scripts/promote.sh <slug> <path-to-blog-checkout>` (dry run), then add `--apply`. This writes into the blog checkout; review the diff and commit/PR **there**.
5. **Archive** – `git mv drafts/<slug> promoted/<slug>` here so the staging area only holds live work.

## Draft format (mirrors the blog)

```
drafts/<slug>/
  edition.md        # front matter: layout, title, date, items[]; optional body
  items/<key>.yml   # one per item: layout, title, url, domain, excerpt, image
```

- `items` in `edition.md` sets which articles appear and their order; each key must match a file in `items/`.
- Item `layout` is one of `hero`, `article`, `image`.
- The `ready` key is staging-only; the promote script strips it.
- `<slug>` becomes the blog URL (`/editions/<slug>/`) and the data folder name, so keep it lowercase-hyphenated and stable.

See `CLAUDE.md` for working conventions when using Claude on this repo.
