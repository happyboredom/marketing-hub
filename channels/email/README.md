# Channel: email

Owner: Lifecycle / email. Approvers: Legal/compliance for consent, claims, offers.
Asset location: `<slug>/assets/email/` — one file per email (`template.md`). The legacy `monthly/` JSON is a reference for a block-based email template if useful.
Publish: schedule/send in the ESP; record send time, segment and suppression lists.

## What the spec must contain
Type (one-off, newsletter, nurture/lifecycle step), segment and suppression, from name/address, subject (+ alternates), preheader, body copy, one primary CTA with link, plain-text version, send date/time and timezone, throttling/frequency rules, A/B plan if any.

## QA checklist
- [ ] Subject/preheader read well together; no misleading subject
- [ ] Merge fields have fallbacks; test with a record missing data
- [ ] All links, UTMs, and unsubscribe work; footer has sender address
- [ ] Consent basis OK for the segment (opt-in, region rules)
- [ ] Rendering tested in major clients/dark mode; plain-text version present
- [ ] Seed/test send reviewed by the approver
- [ ] Suppression and frequency caps applied

## Tracking
UTMs on all links: `utm_source=email&utm_medium=<type>&utm_campaign=<slug>&utm_content=<variant>`. Prefer clicks and conversions over opens.
