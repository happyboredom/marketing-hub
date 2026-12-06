# newsletters

Staging and ideation area. Work happens here first; finished editions are **promoted** to the blog ([happyboredom.github.io](https://github.com/happyboredom/happyboredom.github.io)). Nothing here publishes by itself.

## Stages

A project is a folder (`<slug>/`) that moves through numbered stage folders. **The folder it sits in is its status.** Before every move there's a review gate; don't move it until it's approved.

```
01-ideas/      →  02-drafting/   →  03-ready/      →  04-promoted/
 rough notes      building the      approved,         live on the blog
                  edition           awaiting publish  (archive)
        ▲ gate:           ▲ gate:           ▲ gate:
        approve idea      review content    approve publishing
```

| Move | Gate | Checklist lives in |
|---|---|---|
| 01 → 02 | Approve the idea | `01-ideas/README.md` |
| 02 → 03 | Review the content | `02-drafting/README.md` |
| 03 → 04 | Approve publishing, run promote, merge on blog | `03-ready/README.md` |

Move with `git mv NN-stage/<slug> NN+1-stage/<slug>` so history follows the project. Sending a project backward (e.g. 03 → 02 after a change) is fine.

Each stage folder has a `README.md` (human gate checklist) and a `CLAUDE.md` (what Claude may and must not do at that stage). Claude picks up the stage's `CLAUDE.md` automatically when working in that folder, on top of the root `CLAUDE.md`.

## Other folders

- `templates/edition/` – starter `edition.md` + `items/` to copy into `02-drafting/<slug>/`
- `scripts/promote.sh` – copies a project from `03-ready/` into a local blog checkout. Dry run unless `--apply`; never commits. Refuses anything not in `03-ready/`.
- `monthly/` – legacy 2023 email JSON; separate from this workflow.

## Edition format (mirrors the blog)

```
<slug>/
  edition.md        front matter: layout, title, date, items[]
  items/<key>.yml   layout (hero|article|image), title, url, domain, excerpt, image
```

`<slug>` becomes the blog URL (`/editions/<slug>/`) and data folder name; keep it lowercase-hyphenated and stable. See `CLAUDE.md` for working rules.
