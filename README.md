![Linux Zero to Admin](assets/banner.svg)

# Linux Zero to Admin

A complete course that takes you from opening a terminal for the first time to administering Linux servers in production. Seventeen modules, 217 lessons, 64 labs and 12 projects, written to be read in order.

This repository is under active construction. What exists is real and has been run; what does not exist yet is listed in `PROGRESS.md` and is never described as finished.

## Who this is for

- Someone who has never used Linux and wants a job doing it
- IT support staff moving towards system administration
- Network and datacenter engineers who need Linux fluency
- DevOps engineers who inherited servers they did not build
- Security practitioners who need to understand what they defend

No previous Linux or programming experience is assumed. You need a computer that can run a virtual machine: 16 GB of RAM recommended, 60 GB of free disk.

## What you will be able to do

By the end you can install and harden a Linux server, manage users, storage, networking and services, write and schedule scripts, diagnose a system that will not boot, defend a host against common attacks, and explain the design in writing.

## Roadmap

![Learning roadmap](assets/roadmap.svg)

| Stage | Modules | You learn to |
|---|---|---|
| 1. Get a lab | 00 | Build, snapshot and recover disposable systems |
| 2. Find your feet | 01 to 05 | Shell, files, streams, accounts, permissions |
| 3. Run a system | 06 to 08 | Boot, processes, packages, storage |
| 4. Serve and defend | 09 to 13 | Networking, remote access, scripting, services, security |
| 5. Scale | 14 to 16 | Automation, operations, performance, recovery |

## Modules

| # | Module | Lessons | Status |
|---|---|---|---|
| 00 | [Getting started](00-getting-started/README.md) | 10 | Complete: 10 lessons, 3 labs, assessment |
| 01 | [Linux foundations](01-linux-foundations/README.md) | 11 | Complete: 11 lessons, 3 labs, assessment |
| 02 | [Filesystem and files](02-filesystem-and-files/README.md) | 12 | Complete: 12 lessons, 4 labs, assessment |
| 03 | [Text and streams](03-text-and-streams/README.md) | 14 | Complete: 14 lessons, 4 labs, assessment |
| 04 | [Users and groups](04-users-and-groups/README.md) | 11 | Complete: 11 lessons, 3 labs, assessment |
| 05 | [Permissions](05-permissions/README.md) | 10 | Complete: 10 lessons, 3 labs, assessment |
| 06 | [Processes and boot](06-processes-and-boot/README.md) | 14 | Complete: 14 lessons, 4 labs, assessment |
| 07 | [Packages and software](07-packages-and-software/README.md) | 9 | Complete: 9 lessons, 3 labs, assessment |
| 08 | [Storage](08-storage/README.md) | 15 | Complete: 15 lessons, 5 labs, assessment |
| 09 | [Networking](09-networking/README.md) | 18 | Complete: 18 lessons, 5 labs, assessment |
| 10 | [Remote access](10-remote-access/README.md) | 8 | Complete: 8 lessons, 3 labs, assessment |
| 11 | [Shell scripting](11-shell-scripting/README.md) | 15 | Complete: 15 lessons, 4 labs, assessment |
| 12 | [Servers and services](12-servers-and-services/README.md) | 15 | Complete: 15 lessons, 4 labs, assessment |
| 13 | [Security](13-security/README.md) | 20 | Planned |
| 14 | [DevOps](14-devops/README.md) | 12 | Planned |
| 15 | [Datacenter and operations](15-datacenter-and-operations/README.md) | 12 | Planned |
| 16 | [Performance and troubleshooting](16-performance-and-troubleshooting/README.md) | 11 | Planned |

The full scope, with every lesson and its topics, is in `CURRICULUM.md`.

## Quick start

1. Read [how to use this repository](00-getting-started/01-how-to-use-this-repository.md).
2. Build one virtual machine, following [installing Ubuntu Server](00-getting-started/04-installing-ubuntu-server.md). Take a snapshot before you change anything.
3. Work through module 00 in order. It exists to make the rest safe.
4. Keep `PROGRESS.md` open, or your own notes, and tick lessons as you finish the exercises.

Every command in a lesson was run in a lab and the output pasted from that run. If your output differs in a version number or a path, that is normal; if it differs in structure, open an issue.

## How to study

- One lesson at a time, with the terminal open. Reading without typing does not work.
- Do the exercises before reading the solutions. The struggle is the learning.
- After each module, rebuild the lab from a snapshot and repeat the hardest lab from memory.
- Keep a log of every error message you meet and what fixed it. That log becomes your troubleshooting reference.
- Two schedules are provided in `schedule/`: 24 weeks at about ten hours a week, and 12 weeks at about twenty-two.

## Lab setup

Use virtual machines for anything involving boot, disks, networking or systemd. Containers are fine for command and text practice but cannot teach boot or storage honestly.

See `labs-environment/README.md` for the container lab, `labs-environment/vm/VIRTUALBOX.md` and `labs-environment/vm/KVM.md` for virtual machines, and `labs-environment/vm/CLOUD.md` for a single disposable cloud instance with cost controls.

Rules that are not negotiable:

1. Never practise on a system that matters.
2. Snapshot before every lab that changes storage, boot or networking.
3. Destroy cloud instances the same day.

## Progress and honesty

`PROGRESS.md` is the authoritative list of what is written. A lesson is only marked complete when it exists, follows the template, and its commands have been run. `MAINTAINERS/OPEN-ISSUES.md` lists what is unverified, untested or missing, including certification facts that could not be confirmed on an official page.

## Contributing

See `CONTRIBUTING.md`. The short version: one module per pull request, every command run before it is shown, no emoji, no invented output, British English.

## Licence

The written lessons are licensed under [CC BY-SA 4.0](LICENSE). The scripts and code examples are licensed under the [MIT licence](LICENSE-CODE). Attribution requirements and third-party assets are recorded in `ATTRIBUTIONS.md`.
