# 02-drafting

Build the edition here in the blog's format. Start from `templates/edition/`:

```
02-drafting/<slug>/
  notes.md          (carry over from ideas)
  edition.md
  items/<key>.yml
```

**Gate to 03-ready — review the content:**
- [ ] Every item in `edition.md` has a file in `items/`; layouts are hero/article/image
- [ ] URLs verified, domains correct, no `TODO` markers left
- [ ] Excerpts and images checked; title, date and slug final
- [ ] Order of items is right

Move: `git mv 02-drafting/<slug> 03-ready/<slug>`
