# Channels

A project's plan (`03-planning`) picks channels; each deliverable is built under `<slug>/assets/<channel>/` and is reviewed and published according to that channel's folder here.

Each channel folder has:
- `README.md` — owner, approvers, publish method, QA checklist, tracking, what the asset must contain
- `CLAUDE.md` — what Claude may and must not do for that channel
- `template.md` (or a template folder) — starting spec for an asset

| Channel | Typical owner | Approvers beyond marketing | Publish method | Primary metrics | Relative lead time* |
|---|---|---|---|---|---|
| `blog` | Content | Editor | `scripts/promote.sh` → blog repo | reads, clicks to site | short |
| `website` | Web / SEO | Brand, sometimes Legal | CMS or site-repo PR | organic traffic, rankings, engagement | short–medium |
| `landing-page` | Growth / web | Brand, Legal (offers/claims) | Page builder or site-repo PR | conversion rate, cost per lead | medium |
| `email` | Lifecycle / email | Legal/compliance (consent, claims) | ESP schedule/send | delivered, opens*, clicks, conversions, unsubscribes | short–medium |
| `in-product` | Product marketing | Product, Design, Engineering | Feature flag / release train | exposure, interaction, activation | longest |

*Lead times are relative defaults, not facts about your org. Set real numbers per channel in each channel README and use them to back-schedule `03-planning`. \*Open rates are unreliable with mail privacy features; weight clicks and conversions.

## Rules that apply to all channels
- Every outbound link carries tracking agreed in `plan.md` (UTM convention below).
- One primary call to action per asset.
- Claims (numbers, comparisons, "best/first/only") are substantiated in `review.md` before approval.
- Accessibility basics: alt text, contrast, readable link text, no info conveyed by color alone.
- Mobile check before review sign-off.

## Tracking convention (adjust to yours)
`utm_source=<channel/platform>&utm_medium=<type>&utm_campaign=<slug>&utm_content=<variant>`
In-product has no UTMs; use event names (`<slug>_<placement>_<viewed|clicked|dismissed>`).

## Multi-channel projects
- One `strategy.md`, one `plan.md`, one message hierarchy; **channel assets adapt the message, they don't invent new ones**.
- Sequence in the plan: usually landing page and website ready *before* email/ads/in-product drive traffic to them.
- A project's `07-scheduled` go decision covers all its channels; if one channel slips, decide in `PROJECT.md` whether the rest launch.
- Keep per-channel status in `launch-log.md` (one row per channel) so partial launches are visible.
