# Onboarding a new brand hub (guided procedure)

For the AI agent, with the person setting up the hub. Goal: turn this fresh template copy into one brand's working hub by filling `brand/`, tuning `channels/`, and wiring the dashboard. A person (the hub owner) is the source of truth; you are the interviewer and scribe.

## Ground rules
- **Never invent** a brand's voice, claims, statistics, approvers, URLs, legal rules or lead times. Unknown → write `TODO` and keep going.
- **One phase at a time, 3–5 questions per turn.** Say which phase you're in ("Phase 3 of 8: Channels"). Accept short answers.
- **Prefer their material over their memory.** Ask whether they have brand guidelines, past campaigns, an audience doc, or a style guide to paste or point to. Read only what they give you or name; don't go searching for the brand on the web unless they ask.
- **Draft, show, confirm, then write.** Summarize what you will put in the file in a few lines; write only after they say yes. Use their words; if you paraphrase, say so.
- **Anything you inferred rather than were told** goes to them as a question, not into the file.
- **Don't record sign-offs.** Approvers listed are the people who will approve later. Mark the brand pack "approved" only if the owner says it is, with their name and the date.
- **Resumable.** After each phase tick its box in `brand/README.md` ("Onboarding progress"). At session start, resume at the first unticked phase.
- **Don't commit, push or delete anything** (including unused channels) without asking first.

## Phases

### 0. Orient
Confirm: this is a fresh copy for exactly one brand/client; the repo is private; who is the hub owner. Explain the plan in 3 lines (8 phases, ~20–30 min, they can stop and resume). Set `brand/README.md` status to `**Status: ONBOARDING in progress.**`

### 1. Identity → `brand/brand.md` (top section)
Brand name (the dashboard displays it), slug, hub owner, timezone/locale, website, one-line description of what the brand does and for whom. Also: template source URL and the date/commit this hub was created from (for later process updates; `TODO` if unknown).

### 2. People and approvers → `brand/brand.md` (approvers table)
Who fills which roles (strategist/owner, program manager, creative lead, reviewers: editorial/brand/legal, analyst, head of marketing) and who approves each of the 8 gates. One person may hold several. Real names only; unknown gates stay `TODO`. Ask who must never be skipped (e.g. legal for claims).

### 3. Channels → `brand/brand.md` (destinations table) and `channels/*`
Which of blog, website, landing-page, email, in-product does this brand actually use? For each used channel: where it publishes (CMS, repo, ESP, flag system), who owns it, required asset format, how publishing happens (manual, PR, script), real lead time, extra approvers. Update that channel's `README.md` with the real values. Tracking: confirm or change the UTM convention in `channels/README.md`.
For unused channels, propose deleting their folders; delete only after explicit yes (otherwise note "unused" in `brand.md`). If a publish script is needed, note it as a follow-up for `scripts/brand/`; don't write one now unless asked.

### 4. Voice → `brand/voice.md`
Ask for existing guidelines or 2–3 real pieces they consider "on brand" and one that isn't. Then confirm: tone, words/phrases used and avoided, person/tense/reading level, formatting habits. Quote real examples with where they came from.

### 5. Audience and messaging → `brand/messaging.md`
Audiences (needs, where they are), brand promise, up to three pillars, proof points. **Every proof point needs a source** (link or document); without one, tag it `unverified`. Positioning vs. alternatives only if they have a view.

### 6. Compliance → `brand/compliance.md`
Claims needing substantiation, what always needs legal review, required disclosures and unsubscribe/consent rules by region, content-rights rules, restricted words/topics. Ask who owns this. It's fine, and common, to leave much of it `TODO` with a named owner; say that rather than guessing industry rules.

### 7. Wiring
- Run `python3 scripts/dashboard.py` and confirm it shows the right brand name (empty pipeline is expected).
- Tell them to add this hub's path to the portfolio `hubs.txt` (kept outside the hubs).
- Offer to create the first project from `templates/project/` into `01-research/<slug>/` with roles prefilled from phase 2 (only if they want one now).

### 8. Wrap-up
1. List every remaining `TODO` in `brand/` and `channels/` (`grep -rn TODO brand channels`), grouped by who can resolve it.
2. Add a row to `brand/brand.md`'s change log: date, "Initial onboarding", who ran it.
3. Status line in `brand/README.md`: if nothing blocks real work, `**Status: onboarded YYYY-MM-DD** (open TODOs: N)`; else leave `ONBOARDING in progress` and say what's blocking.
4. Show a short summary of what was written and what's open, and ask whether to commit (suggest message `Onboard <brand>: fill brand pack and channels`). Do not push unless asked.
