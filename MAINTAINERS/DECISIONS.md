# Decision log

Every decision that shapes the repository, with the reason and the date. When a decision is reversed, the entry stays and the reversal is added below it.

| # | Date | Decision | Reason |
|---|---|---|---|
| 1 | 2026-12-12 | British English | One spelling and vocabulary across 217 lessons |
| 2 | 2026-12-12 | Ubuntu Server 26.04 LTS and Rocky Linux 10 as baselines | Both current, free, and they cover the two command dialects readers meet at work |
| 3 | 2026-12-12 | Kali used only in an isolated lab | It is a security toolkit, not a server distribution |
| 4 | 2026-12-12 | VMs for boot, storage and networking; containers for command and text lessons | Containers cannot honestly demonstrate kernel, boot or block-device behaviour |
| 5 | 2026-12-12 | Mermaid for most diagrams, SVG only where Mermaid cannot express the drawing | Diffs stay readable and diagrams render in both GitHub themes |
| 6 | 2026-12-12 | Text CC BY-SA 4.0, code MIT | Readers can reuse teaching material with attribution; scripts stay easy to copy |
| 7 | 2026-12-12 | `PROGRESS.md` is the completeness source of truth, checked by `scripts/check-progress.sh` | Prevents a module being described as finished when files are missing |
| 8 | 2026-12-12 | Module READMEs link only files that exist | No dead links, no promises in place of content |
| 9 | 2026-12-12 | Certification facts only from official pages, dated in `SOURCE-LOG.md` | Exam codes and prices change; memory is not a source |
| 10 | 2026-12-12 | One branch and one pull request per module | Reviewable units, clear history, no force pushes needed |
| 11 | 2026-12-12 | `CURRICULUM.md` is generated from `tools/curriculum-data.json` by `scripts/build-curriculum.py` | 217 lessons in one hand-edited file drift immediately; a generator keeps counts, links and order consistent |
| 12 | 2026-12-12 | Links point only at files that exist; plans show paths in backticks | A plan that links to unwritten files produces dead links on every page, and dead links train readers to ignore warnings |
| 13 | 2026-12-12 | Verification tools run from containers where the host lacks them | ShellCheck and mermaid-cli run identically in CI, so local results match what a reviewer sees |
