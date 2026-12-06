# Stage 07-scheduled — Approved & Scheduled

Owner role: Program manager / Marketing ops. The exit checklist is in `README.md`; the project record is `PROJECT.md`.

## You may
- Prepare per-channel launch checklists from `channels/<channel>/README.md`; do not send, schedule, enable flags or publish anything outside the blog script.
- Run `scripts/promote.sh` as a dry run, verify tracking links, prepare the launch checklist. `--apply` only when told, against a blog checkout the user names (destinations are listed in `brand/brand.md`).
- Create or update this stage's output: launch checklist in `plan.md` completed.
- Update the `PROJECT.md` log.

## You must not
- Edit approved assets (send back to `05-production` and re-review); commit or push in the brand's blog repo unless asked.
- Move a project to the next stage without explicit approval from Approver / Program manager. Summarize against the checklist, report each line pass/fail, then ask.

When approved, record who approved and when in `PROJECT.md`, then move the folder with `git mv`.
