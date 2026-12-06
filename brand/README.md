# Brand pack

Everything that differs between brands lives here. The stages, templates and scripts are shared and should not carry brand specifics.

**Status: TEMPLATE — unfilled.**
(The agent updates this line during onboarding: `ONBOARDING in progress`, then `onboarded <date>`.)

## Onboarding progress (see `ONBOARDING.md`)
- [ ] 0 Orient
- [ ] 1 Identity
- [ ] 2 People and approvers
- [ ] 3 Channels
- [ ] 4 Voice
- [ ] 5 Audience and messaging
- [ ] 6 Compliance
- [ ] 7 Wiring
- [ ] 8 Wrap-up

| File | Holds |
|---|---|
| `brand.md` | Name, slug, owners, approvers per gate, publishing destinations per channel |
| `voice.md` | Tone, vocabulary, do/don't, examples |
| `messaging.md` | Audiences and the message hierarchy projects inherit |
| `compliance.md` | Claims rules, legal review triggers, disclosures, consent |

Rules for filling it in:
- Use real values or leave `TODO`. Don't invent facts; unverified items block the gate.
- Claude reads these before drafting. Keep them short and specific so they actually get used.
- Changes here affect every in-flight project; log material changes in `brand.md`'s change log.
