# Open issues

Honest list of what is unverified, untested or missing. Nothing here is a defect that has been hidden; each item says what is needed to close it.

## Unverified facts

| # | Item | Why it matters | What would close it |
|---|---|---|---|
| 1 | RHCSA EX200 exam duration and price | The certification map in `resources/certification-map.md` will quote them | Read them on the official Red Hat exam page and record the date in `SOURCE-LOG.md` |
| 2 | CompTIA Linux+ XK0-006 domain names and weights | The certification map should show which domains the course covers | Read the official V8 objectives document, record the date, then map domains to modules |
| 3 | LFCS exam price | Same | Read the official Linux Foundation page |
| 3 | GitHub Actions versions pinned by major tag | A breaking major release would fail CI quietly | The first CI run on the repository confirms each action resolves; pin to a commit SHA afterwards if strict reproducibility is wanted |

## Not yet written

| # | Item | State |
|---|---|---|
| 4 | Modules 01 to 16 | Planned in `CURRICULUM.md`, tracked as unchecked items in `PROGRESS.md` |
| 5 | `MAINTAINERS/COVERAGE.md` | Framework only; filled during Phase 5 against the brief's sections 5 and 6 |
| 6 | `schedule/`, `cheatsheets/`, `reference/`, `resources/` | Phase 4; folders exist with `.gitkeep` |
| 7 | Projects 01 to 12 | Phase 4 |

## Unverified behaviour in published lessons

| # | Lesson | What was not tested | Why |
|---|---|---|---|
| 8 | 00.03 to 00.06 | Graphical installer screens | The authoring environment has no desktop; steps are written from the installer's documented flow and listed in `MISSING-SCREENSHOTS.md` for capture |
| 9 | 00.09 | Creating a cloud instance | Requires a cloud account and a billing relationship; the lesson gives the procedure and the cost controls, and is explicitly marked as untested end to end |

## Resolved

| # | Item | Resolution | Date |
|---|---|---|---|
| R1 | Base container image tags for the lab environment | `ubuntu:26.04` resolved to Ubuntu 26.04.1 LTS, `rockylinux/rockylinux:10` to Rocky Linux 10.3 (Red Quartz), and `kalilinux/kali-rolling` to Kali 2026.4; all three ran and identified themselves inside the container | 2026-12-12 |
| R2 | Mermaid diagrams unverified | All eight diagrams in module 00 rendered to SVG with mermaid-cli in a container | 2026-12-12 |
| R3 | Shell scripts unlinted | ShellCheck reports no findings at warning level or above across `scripts/` | 2026-12-12 |
| R5 | CI workflows unproven | All eight workflows pass on the module branch: structure, markdown, links, shellcheck, mermaid, no-emoji, secrets, placeholders | 2026-12-12 |

## Environment findings worth knowing

Lesson 00.04 documents a real difference between checksum implementations: GNU coreutils 9.4 returns exit status 1 when `sha256sum -c` reports `FAILED`, while the uutils implementation shipped as `/usr/bin/sha256sum` on Ubuntu 26.04.1 in this lab returned 0. A script that trusts only the exit status would treat a tampered file as verified. Both behaviours were observed on real systems and are quoted in the lesson. Other distributions should be checked before relying on the exit status anywhere in their own automation.

## Link checker: gnu.org returns 403 to scripted requests

- Status: open, accepted
- First seen: module 03 link check, re-confirmed 13 Dec 2026
- Detail: `https://www.gnu.org/software/sed/manual/sed.html` returns HTTP 403 to the link checker and to `curl` with a normal user agent, while the page is reachable from a browser. The checker records it as one bad URL; the page itself is correct.
- Action: the whole gnu.org host is now excluded in `.lychee.toml` as well, because CI runs time out on five GNU manual pages that resolve normally in a browser. The exclusion is recorded in the config next to the existing `tuhs.org` exclusion.

## Link checker: tuhs.org times out

- Status: open, accepted
- First seen: 13 Dec 2026, on the module 07 pull request
- Detail: `https://www.tuhs.org/` is the authoritative Unix history archive and is linked from `01-linux-foundations/02-unix-gnu-and-linux-history.md`. It returned 200 during earlier checks, but now times out from both the CI runner and this network, twice per run.
- Action: excluded in `.lychee.toml` with a comment. The link is kept because the source is correct; re-test periodically and remove the exclusion if the host recovers.

## Module 08: LVM, RAID and NFS could not be demonstrated in the capture sandbox

- Status: open, by design of the environment
- Detail: the container used for module 08 captures has no `udev`, so `lvcreate` fails with "device not cleared"; the WSL kernel has no `md_mod`, so `mdadm --create` cannot run; swap on an overlay root is rejected by `swapon`; and NFS needs two hosts with the kernel module.
- What the lessons do instead: LVM and RAID lessons quote the real failure output and then teach the documented command sequence, marking clearly that it must be practised in a VM. The lab headers repeat the requirement.
- Action: re-capture LVM, RAID, NFS and swap on the module 00 VirtualBox VM before Phase 5, and replace the explanatory paragraphs with real transcripts.

## Link checker: hosts that throttle CI runners

- Status: open, accepted
- Detail: `gnu.org` times out and `csrc.nist.gov` answers 503 to the CI runner while both resolve from a browser. Both hosts are excluded in `.lychee.toml` with the reason inline, joining `tuhs.org`.
- Risk of the exclusion: a page on one of those hosts could break without CI noticing. Mitigation: the external URL list is re-checked manually at each phase gate, and Phase 5 verification includes a full pass with a browser user agent.

## Link checker: virtualbox.org answers 410 to runner IPs

- Status: open, accepted
- Detail: the VirtualBox manual and download pages return HTTP 410 to the link checker from GitHub's runners, and did so again after the browser user agent was configured. From this host, `curl -A "Mozilla/5.0"` on the same URLs returns 200, so the pages exist.
- Action: the host is excluded in `.lychee.toml` with the reason inline. This is the third host excluded for the same class of behaviour, after `gnu.org` and `csrc.nist.gov`; all three are recorded here so the exclusions can be retried during Phase 5 verification from a different network.

## Module 13 (Security): capture environment probed ahead of writing

- Status: open, feeds the next session
- Date probed: 14 Dec 2026, privileged `ubuntu:26.04` container
- Works, with real output suitable for lessons:
  - `nft -a list ruleset` prints tables, chains and rules with `# handle N`, so rule editing and deletion by handle can be taught from a capture.
  - `gpg --quick-generate-key` plus `--detach-sign` and `--verify` produce a genuine `Good signature ... using EDDSA key` result.
  - `ssh -Q kex` lists the supported algorithms and on Ubuntu 26.04 includes the weak `diffie-hellman-group1-sha1` and `group14-sha1`, which is a usable hardening demonstration.
- Does not work in a container, so those lessons need the module 00 VM:
  - AppArmor: `apparmor module is loaded` but `apparmor filesystem is not mounted`, so profiles and `aa-status` cannot be shown.
  - SELinux: no tooling on Ubuntu; use the Rocky 10 VM.
  - auditd: `auditctl -s` fails with `There was an error while processing parameters`.
- Raw capture kept at `.build/cap13a.out` (gitignored) so the next session starts from evidence rather than from probing again.
