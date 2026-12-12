# Source log

What was read, when, and what it actually said. This file exists so that no fact in this repository rests on memory.

Checked: 12 December 2026.

## Verified facts

| Fact | Value | Source | Notes |
|---|---|---|---|
| CompTIA Linux+ exam code | XK0-006, version V8 | <https://www.comptia.org/en-us/certifications/linux/> | Page states exam series code XK0-006 and version V8 |
| Linux+ launch date | 15 July 2025 | same | Stated as launch date |
| Linux+ format | Maximum 90 questions, 90 minutes, passing score 720 on a 100 to 900 scale | same | Recommended experience: 12 months of hands-on Linux server work |
| LPIC-1 objectives version | 5.0 | <https://wiki.lpi.org/wiki/LPIC-1_Objectives_V5.0> | Page states that these objectives are version 5.0 |
| LPIC-1 exam codes | 101-500 and 102-500 | <https://www.lpi.org/our-certifications/lpic-1-overview/> | LPIC-1 requires passing both exams |
| RHCSA exam code and basis | EX200, based on Red Hat Enterprise Linux 10 | <https://www.redhat.com/en/services/training/ex200-red-hat-certified-system-administrator-rhcsa-exam> | Objectives grouped into ten categories; no weights published |
| RHCSA objective groups | Essential tools; software including Flatpak; simple shell scripts; running systems; local storage; file systems; deploy, configure and maintain; basic networking; users and groups; security | same | Ten groups as listed on the exam page |
| LFCS duration and validity | 2 hours, valid 2 years | <https://training.linuxfoundation.org/certification/linux-foundation-certified-system-administrator-lfcs/> | Proctored and performance based |
| LFCS domain weights | Operations and deployment 25%; networking 25%; storage 20%; essential commands 20%; users and groups 10% | same | Read from the Domains and Competencies section |
| Ubuntu 26.04 LTS | Released 23 April 2026, codename Resolute Raccoon | <https://ubuntu.com/blog/canonical-releases-ubuntu-26-04-lts-resolute-raccoon> and <https://documentation.ubuntu.com/release-notes/26.04/> | Debian-family baseline |
| Rocky Linux current line | 10.3 released November 2026, following RHEL 10.3 | <https://rockylinux.org/> and <https://linuxiac.com/rocky-linux-10-3-released-with-kernel-6-12-gcc-16-and-security-updates/> | RHEL-family baseline |
| Kubernetes stable version | v1.37.4 | <https://dl.k8s.io/release/stable.txt> | Read directly from the release channel |

## Deliberately not stated

Sought but not confirmed on an official page, so the repository does not state them. Each is tracked in `MAINTAINERS/OPEN-ISSUES.md`.

| Item | Why it is missing |
|---|---|
| RHCSA exam duration and price | The exam page did not render these fields in a way that could be read reliably in this session |
| CompTIA Linux+ XK0-006 domain names and weights | The official V8 objectives PDF was not read in this session; only exam-level facts were confirmed |
| LFCS price | Not read from an official page |
| Ubuntu 26.04 kernel and desktop component versions | Reported on third-party sites only; not needed for the curriculum, so not repeated |
| Package versions of nginx, PostgreSQL, MariaDB and similar | They change with every point release; lessons teach the reader to check the version on their own system instead of hard-coding one |

## Rules applied

1. No exam detail appears in the repository unless it was read on an official page.
2. Third-party pages were used only to locate official pages, never as the final authority.
3. Version numbers in lessons are produced by commands on the reader's system during verification, not typed from a table.
4. Links added to `resources/` are opened before they are added and recorded in `resources/link-check-log.md` with the date checked.

## Environment verification, 12 December 2026

Commands and outputs used in the published lessons were produced in these environments, not typed from memory.

| Environment | Version observed | Used for |
|---|---|---|
| WSL2 Ubuntu | 26.04.1 LTS (Resolute Raccoon), kernel 6.18.58.1-microsoft-standard-WSL2 | shell output in lessons 00.01, 00.02, 00.04 and 00.07; checksum demonstrations |
| Docker | client and server 29.9.3 | container output in lesson 00.08 |
| `ubuntu:26.04` image | Ubuntu 26.04.1 LTS | container lesson; lab environment |
| `rockylinux/rockylinux:10` image | Rocky Linux 10.3 (Red Quartz), dnf 4.20.0 | lesson 00.05 output; lab environment |
| `kalilinux/kali-rolling` image | Kali GNU/Linux Rolling, VERSION_ID 2026.4 | lesson 00.06 output |
| GNU coreutils 9.4 (Ubuntu 24.04 image) | `sha256sum -c` exit status 1 on mismatch | lesson 00.04 comparison |
| uutils coreutils 0.8.0 (Ubuntu 26.04.1) | `sha256sum -c` exit status 0 on mismatch, text reports FAILED | lesson 00.04 warning |
| ShellCheck (koalaman/shellcheck:stable image) | no findings at warning level | scripts |
| mermaid-cli (minlag/mermaid-cli image) | 8 of 8 diagrams rendered | lesson diagrams |

Three vendor checksum lines from <https://releases.ubuntu.com/26.04/SHA256SUMS> are quoted verbatim in lesson 00.04 as an example of the published file format.

## Anonymisation of captures

Usernames and hostnames in captured output are replaced with generic values such as `student` and `ubu-lab` before a capture is pasted into a lesson. Sizes, inode numbers, timestamps, modes and group names are left exactly as captured. The replacement changes no field that a lesson explains, and every capture remains a real run with only identifying strings substituted.
