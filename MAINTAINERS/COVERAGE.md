# Coverage map

Maps every topic required by the brief to the file that teaches it. This file is completed during Phase 5, by reading the brief line by line and opening the file named for each topic.

Status: framework. The topic list is fixed now; the file column is filled as modules are written and verified, and the Phase 5 pass confirms that each topic is actually covered rather than merely assigned.

## How the check works

1. Take the brief, section 5 and section 6.
2. For each listed topic, name the file that covers it.
3. Open the file and confirm the topic is explained, not just mentioned.
4. If a topic is split across files, name the primary file and the supporting ones.
5. Any topic with no file is a gap; it is either written or listed in `OPEN-ISSUES.md` as out of scope with a reason.

## Module level mapping

| Brief topic area | Primary file | Supporting |
|---|---|---|
| 00 Getting started | `00-getting-started/` | `labs-environment/` |
| 01 Foundations | `01-linux-foundations/` | `reference/glossary.md` |
| 02 Filesystem and files | `02-filesystem-and-files/` | `reference/filesystem-map.md` |
| 03 Text and streams | `03-text-and-streams/` | `cheatsheets/text-processing.md` |
| 04 Users and groups | `04-users-and-groups/` | `cheatsheets/users-and-permissions.md` |
| 05 Permissions | `05-permissions/` | `cheatsheets/users-and-permissions.md` |
| 06 Processes and boot | `06-processes-and-boot/` | `cheatsheets/processes-and-systemd.md` |
| 07 Packages and software | `07-packages-and-software/` | `cheatsheets/packages-and-updates.md` |
| 08 Storage | `08-storage/` | `cheatsheets/storage-and-filesystems.md` |
| 09 Networking | `09-networking/` | `reference/ports.md`, `cheatsheets/networking.md` |
| 10 Remote access | `10-remote-access/` | `cheatsheets/remote-access-and-ssh.md` |
| 11 Shell scripting | `11-shell-scripting/` | `cheatsheets/bash-scripting.md` |
| 12 Servers and services | `12-servers-and-services/` | `resources/official-documentation.md` |
| 13 Security | `13-security/` | `cheatsheets/security-and-firewalls.md` |
| 14 DevOps | `14-devops/` | `cheatsheets/git-containers-ansible.md` |
| 15 Datacenter and operations | `15-datacenter-and-operations/` | `schedule/role-paths/sysadmin.md` |
| 16 Performance and troubleshooting | `16-performance-and-troubleshooting/` | `reference/exit-codes.md` |
| Section 6 lesson template | `MAINTAINERS/STYLE-GUIDE.md` | `templates/LESSON-TEMPLATE.md` |
| Section 9 labs and projects | `projects/` | module `labs/` folders |
| Section 10 schedule and resources | `schedule/`, `resources/` | `README.md` |
| Section 11 verification | `scripts/`, `.github/workflows/` | this file |

## Lesson level mapping

Lesson-level rows are added module by module, in the same pull request that publishes the module. A module is not complete until its rows exist and each one has been opened and checked.

## Module 00, lesson level

Row format: brief topic, file, status.

| Topic | File | Status |
|---|---|---|
| Using the repository, study order | `00-getting-started/01-how-to-use-this-repository.md` | Written, commands run |
| Lab safety, blast radius, snapshots | `00-getting-started/02-what-a-lab-is-and-why-you-need-one.md` | Written, commands run |
| Hypervisor, installing VirtualBox | `00-getting-started/03-installing-virtualbox.md` | Written; installer screens not captured |
| Installing Ubuntu Server, checksum verification | `00-getting-started/04-installing-ubuntu-server.md` | Written; checksum commands run, installer screens not captured |
| Installing a RHEL-family system | `00-getting-started/05-installing-rocky-linux.md` | Written; version output from the container image, installer screens not captured |
| Installing Kali, authorisation rule | `00-getting-started/06-installing-kali-linux.md` | Written; version output from the container image, installer screens not captured |
| WSL | `00-getting-started/07-wsl-as-a-quick-lab.md` | Written, commands run on the authoring machine |
| Containers as a lab, when they are the wrong tool | `00-getting-started/08-containers-as-a-lab.md` | Written, commands run |
| Lab setup, three options | `labs-environment/README.md` | Written; image tags verified, compose stack not yet built end to end |
| Lab 01 to 03 | `00-getting-started/labs/` | Written; virtual machine steps untested here |

Open items for this module are listed in `OPEN-ISSUES.md`; the graphical installer steps are the main gap.
