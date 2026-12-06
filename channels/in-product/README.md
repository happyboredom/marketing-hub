# Channel: in-product

Owner: Product marketing. Approvers: Product, Design, Engineering (and Legal for pricing/claims).
Asset location: `<slug>/assets/in-product/` — spec (`template.md`) plus design files/copy deck.
Publish: via a feature flag or release train; marketing doesn't ship it alone. Dependencies: an eng ticket, design handoff, release date, analytics events.

## What the spec must contain
Placement/surface (modal, tooltip, banner, empty state, onboarding step, changelog), trigger and targeting (who sees it, when, how often, how to dismiss), copy with character limits per component, design spec and states, localization needs, the action it drives, success event and guardrail metrics, experiment plan, kill switch.

## QA checklist
- [ ] Copy fits limits in all states and locales; no truncation
- [ ] Targeting correct (and excluded cohorts excluded); frequency cap works
- [ ] Dismiss/close works and persists; not blocking critical flows
- [ ] Keyboard and screen-reader accessible; contrast
- [ ] Analytics events fire: `<slug>_<placement>_viewed|clicked|dismissed`
- [ ] Verified in staging; rollout plan and kill switch confirmed by Eng
- [ ] Doesn't conflict with other in-product messages that week

## Tracking
Events, not UTMs. Guardrails: support tickets, churn/opt-outs, core-task completion.
