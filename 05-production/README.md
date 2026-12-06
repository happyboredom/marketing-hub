# 05-production — Production

**Owner role:** Creators: writer, designer, developer
**Inputs:** `brief.md`.
**Produces:** `assets/<channel>/` per deliverable, each following that channel's spec in `channels/<channel>/`

## Gate to 06 — exit criteria (approver: Reviewer)
- [ ] Every deliverable in the brief exists in final-candidate form
- [ ] URLs, links and facts verified; no `TODO` markers
- [ ] Each asset matches its channel spec (`channels/<channel>/template.md`) and the channel QA checklist is pre-checked
- [ ] Creator self-check against the brief done
- [ ] Creator hands off for review (`review.md` started)

Move: `git mv 05-production/<slug> 06-review/<slug>`
Sending a project back a stage is normal; note why in the project's `PROJECT.md` log.
