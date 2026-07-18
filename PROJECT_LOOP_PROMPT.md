# Project loop

1. Read `AGENTS.md`, this file, and `.ai/PROJECT_STATE.md`; inspect Git status, recent log, and remote.
2. Choose one bounded task: privacy/data loss, truth/evidence, broken flow, failed check, accessibility/mobile, performance, then approved feature work.
3. State target files, acceptance criteria, and verification before editing.
4. Preserve bilingual parity, RTL, unrelated work, and the existing Flavor identity.
5. Run `python3 scripts/check_static.py` and the inline-JavaScript syntax check; use a real 390px browser smoke for UI changes.
6. Review the complete diff and keep `.ai/PROJECT_STATE.md` to 40 lines or fewer.
7. Commit on a non-protected branch. Push or preview only after checks and a secret scan; never promote production automatically.
