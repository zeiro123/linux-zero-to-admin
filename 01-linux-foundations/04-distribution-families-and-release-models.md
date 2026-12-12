---
title: Distribution families and release models
module: 01
lesson: 04
difficulty: beginner
time: 25 minutes
prerequisites: [01-03]
---

# Distribution families and release models

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 01.03 |

## What you will be able to do

- Name the main distribution families and what each is for.
- Explain the difference between fixed and rolling releases.
- Predict how often a given system needs patching, and why.
- Choose a distribution for a described workload, and justify the choice.

## Why it matters

A team installs the newest Ubuntu on a production database, then discovers it receives a major PHP upgrade mid-year and breaks the application. Another team runs an unsupported release for two years and fails an audit. Both are release-model mistakes, not technical ones.

Release models decide your patch cadence, your upgrade window and your support boundary. Reading them correctly is a planning skill that prevents incidents.

## In plain language

Some cars are serviced on a schedule: same model, small fixes, a new model every few years. Others are built continuously: new parts every week, and you keep up or fall behind.

Neither is wrong. What matters is that you know which kind you are driving, and that you do not put a continuously changing car into a job that needs a predictable one.

## Technically

A distribution's **release model** describes how versions arrive and how long they are supported.

| Model | How it works | Examples |
|---|---|---|
| Fixed, long support | A version is frozen; security fixes are backported; new features arrive in the next major release | Ubuntu LTS, Debian stable, RHEL, Rocky, Alma, SUSE Linux Enterprise |
| Fixed, short support | Same, with a shorter window and faster feature churn | Fedora, non-LTS Ubuntu |
| Rolling | Packages advance continuously; there is no version number to freeze | Arch, openSUSE Tumbleweed, Kali |
| Semi-rolling, hybrid | A stable base with newer applications layered on | Some container images and desktop spins |

**Backporting** is the mechanism that makes long support possible: a fix from a newer upstream release is applied to the older packaged version, so the version number stays stable while the defect is fixed. That is why a two-year-old package can still be secure.

**Families** describe shared packaging and administration:

| Family | Package tooling | Administration style |
|---|---|---|
| Debian | `apt`, `dpkg`, `.deb` | `apt` preferences, netplan on servers |
| RHEL | `dnf`, `rpm`, `.rpm` | `nmcli`, firewalld, SELinux |
| SUSE | `zypper`, `rpm` | YaST, firewalld |
| Arch | `pacman` | Minimal defaults, rolling updates |

Ubuntu is Debian-family but not Debian: it has its own release cadence, kernel policy and defaults.

## Diagram

```mermaid
flowchart LR
    A[Distribution] --> B{Fixed or rolling}
    B -->|Fixed| C[Version frozen]
    C --> D[Backported security fixes]
    D --> E[Scheduled major upgrade]
    B -->|Rolling| F[Continuous updates]
    F --> G[Small frequent changes]
    G --> H[Occasional manual intervention]
    A --> I{Family}
    I --> J[Debian: apt]
    I --> K[RHEL: dnf]
    I --> L[SUSE: zypper]
    I --> M[Arch: pacman]
```

The first decision is the release model, because it sets your rhythm. The second is the family, because it sets your tools.

## Commands

### Reading a system's release model

Purpose: identify the version and codename your system reports.

```bash
grep -E 'VERSION_ID|VERSION_CODENAME' /etc/os-release
```

```text
VERSION_ID="26.04"
VERSION_CODENAME=resolute
```

Line by line: `VERSION_ID` is the version a support contract refers to; `VERSION_CODENAME` is the name used in repository addresses and documentation. `lsb_release -sc` prints the same codename and is the shorter form when `lsb-release` is installed.

### Checking what a system is supported as

Purpose: confirm the release line, not just the number.

```bash
cat /etc/os-release | head -4
```

On Ubuntu this prints `PRETTY_NAME="Ubuntu 26.04.1 LTS"`, where `LTS` is the support promise. On Rocky it prints the release string, and the minor number in `10.3` tells you the current point release within the same major line.

Support windows change; the authoritative statement is always the distribution's own release and lifecycle page, not a blog post. Lesson 01.09 teaches how to find that page from the system itself.

## Files and configuration

| File | Purpose |
|---|---|
| `/etc/os-release` | Identity: name, version, codename, links |
| `/etc/debian_version` | Debian base version on Debian-family systems |
| `/etc/redhat-release` | A copy of the release string on RHEL-family systems |
| `/etc/apt/sources.list.d/` | Which repositories, and therefore which release line, receive updates |
| `/etc/yum.repos.d/` | The same for RHEL-family systems |

## Guided walkthrough

1. Print the identity of your machine.

   ```bash
   grep -E 'PRETTY_NAME|VERSION_ID|VERSION_CODENAME' /etc/os-release
   ```

2. Find the repository the system updates from.

   ```bash
   grep -rh '^deb ' /etc/apt/sources.list /etc/apt/sources.list.d/ 2>/dev/null | head -3
   ```

   On Rocky, list the repositories instead:

   ```bash
   dnf repolist
   ```

3. Classify the model in one word: fixed, rolling, or unknown.

4. Find the distribution's lifecycle page from `/etc/os-release` (`HOME_URL`, `SUPPORT_URL`) and confirm the support end date for your release.

5. Write one sentence for each of your two lab machines: how often it receives feature changes, and when it stops receiving security fixes.

## Common mistakes

### Running a rolling distribution on a production database

Cause: choosing by novelty or by developer preference.

Fix: production wants a fixed release with a backport policy. Rolling is for workstations, containers with pinned images and lab machines.

### Upgrading the major version to fix one package

Cause: the fix is only in a newer release.

Fix: check for a backport first, then plan a major upgrade as a project with testing and rollback.

### Mixing repositories from different releases

Cause: adding a newer repository to an older system to install one package.

Fix: this pulls in libraries the system was not built against. Use backports repositories where the distribution provides them.

## Security notes

- An unsupported release stops receiving security fixes without stopping. Check the support end date at install time, not at audit time.
- Mixing repository releases can break the package manager and, with it, your ability to patch.
- Rolling distributions reduce the time between upstream fixes and your machine, but also reduce the time you have to test.
- Distribution signing keys matter: verify what you add. Module 07 covers repository trust.

## Who uses this

- System administrators: patch calendars and upgrade projects follow the release model.
- DevOps engineers: base image choice determines rebuild cadence for every container.
- Network engineers: appliance firmware often follows a fixed model with long support.
- Security practitioners: EOL systems are a standing finding; the model predicts when.
- Support staff: "which version" is a support-contract question, not small talk.

## Debian and RHEL differences

| Question | Debian family | RHEL family |
|---|---|---|
| Identity | `/etc/os-release` | `/etc/os-release` and `/etc/redhat-release` |
| Repositories | `sources.list` and `sources.list.d` | `yum.repos.d` |
| Point release | `10.13` style for Debian | `10.3` style for Rocky and RHEL |
| Major upgrade tool | `do-release-upgrade` on Ubuntu | `leapp` on RHEL |

## Exercises

**Beginner.** Classify your two lab machines as fixed or rolling and record their support end dates.

**Intermediate.** Compare the repository files on both machines. What in each file tells you which release line receives updates?

**Challenge.** A manager asks for "the newest Linux" on a payment server. Write a short reply recommending a model, with two risks of the alternative and one condition under which you would change your answer.

## Knowledge check

1. What is backporting, and why does it matter for version numbers?
2. Name two rolling and two fixed-release distributions.
3. What does `LTS` promise, and where is the promise stated?
4. Why is mixing repository releases dangerous?
5. Which two decisions does a distribution's release model drive for an administrator?

## Summary and further reading

Release model sets your rhythm; family sets your tools. Fixed releases with backports give predictability and long support; rolling gives freshness and continuous change. Choose by workload, write down the support end date, and never mix release lines in one system.

- Ubuntu release cycle: <https://ubuntu.com/about/release-cycle>
- Debian releases: <https://www.debian.org/releases/>
- Rocky Linux documentation: <https://docs.rockylinux.org/>

## Navigation

Previous: [Kernel versus distribution](03-kernel-versus-distribution.md)
Next: [Open-source licences](05-open-source-licences.md)
Module: [Module 01 overview](README.md)
