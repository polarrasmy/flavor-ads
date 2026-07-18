# Project state

Updated: 2026-07-18

- Status: active independent bilingual agency landing page; preserve its current scope and Flavor identity.
- Product: single-page Arabic/English site for services, work, packages, team, insights, contact, and newsletter.
- Stack: one self-contained HTML file with inline CSS/JavaScript, data-URI logo, Google Fonts/Maps, optional YouTube showreel, localStorage preferences, and `mailto:` forms.
- Baseline: AR/EN and RTL/LTR toggling exist; reduced motion exists; local anchors resolve; GitHub Pages is documented as the current host.
- Current task: enforce the static and inline-JavaScript integrity gates automatically in GitHub Actions.
- Validation: gates pass locally; CI is read-only and does not deploy. The parent PR's real 390px smoke confirms AR/RTL and EN/LTR switching, 390px document width in both languages, proof-first copy, and 44px+ primary controls.
- Evidence blocker: no source ledger was found for the removed project/client/view/year counters, named testimonials, sales claim, or portfolio metrics. Restore only with approved, source-backed records.
- Release: branch and Draft PR only; no automatic GitHub Pages or domain changes.
- Next: merge the truthful-contact PR, then this CI PR; verify the mobile menu focus trap and modal focus restoration without redesigning the page.
