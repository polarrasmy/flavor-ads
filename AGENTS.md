# Flavor site maintenance guide

- Preserve Flavor as a bilingual Arabic/English creative-agency landing page; do not turn it into another product without approval.
- Keep Arabic/English content paired, update `lang` and `dir` together, and preserve RTL behavior.
- Treat clients, work samples, testimonials, performance numbers, years, prices, awards, availability, and addresses as evidence-bound content.
- Do not publish placeholder social links, missing preview assets, or invented case-study proof.
- The forms use `mailto:`; they must not imply confirmed delivery/subscription or erase the visitor's draft automatically.
- Preserve the single-file, no-build implementation unless a scoped migration is approved.
- Run `python3 scripts/check_static.py`; extract the inline script and run `node --check` after JavaScript changes.
- Use a non-protected branch and Draft PR. Never deploy production or change domains automatically.
