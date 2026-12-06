# Channel: landing page

Owner: Growth / web. Approvers: Brand; Legal for offers, pricing, claims, forms collecting data.
Asset location: `<slug>/assets/landing-page/` — spec (`template.md`) plus design/copy files.
Publish: page builder or site-repo PR. Dependencies: form/CRM routing, analytics.

## What the spec must contain
Single conversion goal and audience/traffic source; headline and subhead matching the ad/email that links to it (message match); hero; proof (testimonials, logos, numbers with sources); offer and CTA; form fields (ask the minimum); privacy/consent text; thank-you page and follow-up; variants if A/B testing (hypothesis, success metric, sample/duration plan).

## QA checklist
- [ ] One goal, one primary CTA; navigation minimal
- [ ] Message match with the source campaign
- [ ] Form submits, routes to the right list/CRM, consent captured, thank-you works
- [ ] Conversion event and UTM capture verified end to end (submit a test lead)
- [ ] Mobile, load time, accessibility checked
- [ ] Claims and proof substantiated in `review.md`
- [ ] Noindex decision made (usually noindex for paid-only pages)

## Tracking
UTMs on inbound links; conversion event named `<slug>_<variant>_submit`.
