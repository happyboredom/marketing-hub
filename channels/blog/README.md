# Channel: blog

Owner: Content. Approver: Editor.
Asset location: `<slug>/assets/blog/` with `edition.md` + `items/*.yml` (`edition-template/`).
Publish: `scripts/promote.sh <slug> <blog-checkout>` at `07-scheduled` (dry run, then `--apply`), commit and merge in the blog repo.
Applies only if the brand's blog uses the edition format; otherwise treat the blog like `website`. Blog checkout/repo is listed in `brand/brand.md`.
Format rules: the blog repo's `CLAUDE.md` "Editions" — item layouts `hero | article | image`; every key in `items:` has a matching YAML.

## QA checklist
- [ ] `items:` matches files; layouts valid; date and slug final
- [ ] Every URL verified; domains correct; images load
- [ ] Excerpts are ours, not copied text
- [ ] No `TODO` markers
- [ ] Dry-run of promote.sh succeeds

## Tracking
Outbound links to our own properties carry UTMs; external links stay clean.
