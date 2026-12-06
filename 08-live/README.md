# 08-live — Live / Execution

**Owner role:** Channel owners
**Inputs:** Approved, scheduled assets.
**Produces:** launch-log.md (what shipped, where, when, URLs)

## Gate to 09 — exit criteria (approver: Analyst)
- [ ] Everything shipped as planned; URLs recorded in `launch-log.md`
- [ ] Issues/corrections logged
- [ ] Measurement window defined (e.g. 7/30 days)
- [ ] Owner confirms the window has elapsed

Move: `git mv 08-live/<slug> 09-analysis/<slug>`
Sending a project back a stage is normal; note why in the project's `PROJECT.md` log.
