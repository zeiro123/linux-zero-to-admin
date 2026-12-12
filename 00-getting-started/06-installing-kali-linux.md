---
title: Installing Kali Linux
module: 00
lesson: 06
difficulty: beginner
time: 35 minutes
prerequisites: [00-04]
---

# Installing Kali Linux

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 00.04 |

## What you will be able to do

- Explain what Kali is for, and what it is not for.
- Install Kali into an isolated lab that cannot reach anything you do not own.
- Add tools deliberately instead of installing every package.
- State the authorisation rule that governs every security exercise in this course.

## Why it matters

Kali is the distribution most people meet first in security training, and the most misused. It is a Debian-based system with several hundred security tools packaged. That makes it excellent for an authorised test and dangerous as a daily driver: tools run with high privilege, network defaults favour reachability, and a beginner can scan a network they do not own in under a minute.

The professional skill is not having the tools. It is knowing when you may use them, and being able to prove afterwards what you did.

## In plain language

Kali is a toolbox, not a house. You would not live in a workshop full of saws. You take the tools out when you have a job, in a place where cutting is allowed.

Your lab is that place. It is isolated, it is yours, and nobody else's systems are reachable from it.

## Technically

Kali Linux is a Debian-derived distribution maintained by Offensive Security. It ships a rolling release, so packages move continuously rather than in fixed versions. The default images are:

| Image | What it is | What to use it for |
|---|---|---|
| Installer | A normal Debian-style installer | A permanent lab machine |
| Live | A bootable system running from the medium | Quick use, no persistence |
| Virtual machine images | Pre-built for VirtualBox, VMware and others | Fastest route to a lab machine |
| WSL image | Kali inside Windows Subsystem for Linux | Command-line tools without a GUI |
| Container image | A minimal base image | One tool, one job, disposable |

The last two are the smallest. The container image used while writing this lesson is deliberately minimal: it contains the Kali base system, not the tool collection.

## Diagram

```mermaid
flowchart TD
    ISO[Kali image] --> LAB[Isolated lab network]
    LAB --> T1[Tools installed on demand]
    LAB --> SNAP[Snapshot before each exercise]
    T1 --> AUTH{Written authorisation?}
    AUTH -->|Yes| RUN[Run the test]
    AUTH -->|No| STOP[Stop: not authorised]
    RUN --> LOG[Record commands and results]
```

The decision point in the middle is not decoration. Every offensive technique in this course, and every use of this distribution, sits behind it.

## Commands

### cat /etc/os-release

Purpose: identify the distribution and its rolling version.

```bash
cat /etc/os-release
```

Output from the Kali container image used while writing this lesson:

```text
PRETTY_NAME="Kali GNU/Linux Rolling"
NAME="Kali GNU/Linux"
VERSION_ID="2026.4"
```

Line by line: `Rolling` means there is no fixed release cycle; `VERSION_ID` is the point-in-time snapshot identifier, which changes with each refresh of the images. Two Kali machines built a month apart are not identical, which matters when you compare results.

### apt

Purpose: install and update packages. Kali uses the Debian package manager.

```bash
sudo apt update
sudo apt install nmap
```

Common options:

| Option | Effect |
|---|---|
| `update` | Refresh the package index |
| `install` | Install named packages |
| `upgrade` | Install available upgrades |
| `remove` | Remove a package, keep configuration |
| `purge` | Remove a package and its configuration |

The base container image does not include `nmap`:

```text
nmap not installed
```

Line by line: that output is from `command -v nmap || echo "nmap not installed"`, which asks the shell whether the command exists. It is the standard way to test for a program in a script. The point of the capture is that Kali's base image is small; you add what you need. Install everything and you inherit several gigabytes of tools you cannot explain.

### Checking that a tool is present

```bash
command -v nmap && nmap --version | head -1
```

`command -v` prints the path if the command is found, and returns a non-zero status if it is not. That status is what a script tests, and it is more reliable than parsing the output of `which`.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/apt/sources.list` | Package sources on older images |
| `/etc/apt/sources.list.d/*.list` | Additional sources, including Kali's rolling repository |
| `/etc/apt/apt.conf.d/` | Package manager configuration fragments |
| `/etc/ssh/sshd_config` | SSH server configuration; Kali does not enable the service by default |
| `/root/` | Home directory when you use the live image as root |

Field by field, for a Kali apt source line:

| Field | Meaning | Example |
|---|---|---|
| Type | Repository format | `deb` |
| URI | Base address of the repository | `http://http.kali.org/kali` |
| Suite | Release name | `kali-rolling` |
| Components | Sections of the repository | `main contrib non-free non-free-firmware` |

## Guided walkthrough

Nothing in this walkthrough is offensive; it builds an isolated machine.

1. Download the Kali VirtualBox image from <https://www.kali.org/get-kali/>, or the installer ISO if you prefer a normal installation. Verify the checksum.
2. Import the virtual machine image, or install from the ISO with 2 GB RAM, 2 CPUs and 20 GB disk.
3. Open the machine's network settings. Set adapter 1 to NAT and attach no bridged adapter. If you have no host-only network, use NAT only and never bridge this machine.
4. Boot and log in. If you used the pre-built image, the vendor documents its default credentials on the download page; change the password immediately and do not reuse it.
5. Update the system before installing anything.

   ```bash
   sudo apt update && sudo apt full-upgrade -y
   ```

6. Confirm the version and that the tool you want is absent.

   ```bash
   grep VERSION_ID /etc/os-release
   command -v nmap || echo "nmap not installed"
   ```

7. Install only the tools for the current exercise.

   ```bash
   sudo apt install -y nmap
   ```

8. Take a snapshot named `kali-clean` before you run anything else.
9. Shut the machine down. Leave it powered off unless an exercise needs it: an isolated machine cannot be tested against, but it also cannot be left running by mistake on a network you thought was isolated.

## Common mistakes

### Scanning a network you do not own

Cause: a virtual machine with a bridged adapter on a home or office network, and a command copied from a tutorial.

Fix: host-only or NAT only, and an explicit written scope. This is not a technicality; unauthorised scanning is a criminal offence in many jurisdictions and a dismissal in most jobs.

### `sudo: command not found` on the live image

Cause: the live image logs you in as root, where `sudo` is unnecessary and may not be installed.

Fix: run the command without `sudo`, or create a normal user and use `sudo` from there. Knowing which account you are using is part of knowing what you are doing.

### `E: Unable to locate package <name>`

Cause: the package index is stale or the repository list is wrong.

Fix: `sudo apt update` first. If it persists, check that `/etc/apt/sources.list.d/` points at `kali-rolling` and not at a Debian suite.

### Disk full after installing the tool collection

Cause: `kali-linux-large` and similar metapackages install several gigabytes.

Fix: install individual tools. A 20 GB lab disk is enough for dozens of tools, not for the whole collection.

## Security notes

- Every offensive tool in Kali is for use against systems you own or have written authorisation to test. This course repeats that rule in every security lesson; it is not boilerplate.
- Keep the machine isolated: NAT plus host-only, never bridged by default.
- Do not store real credentials, keys or client data on a Kali machine.
- Snapshot before every exercise, so a mistake costs a rollback rather than a rebuild.
- Detection and prevention are part of every technique taught later in module 13. A test you cannot detect is a gap in your defence, not a success.

## Who uses this

- System administrators: test their own perimeter, with authorisation.
- DevOps engineers: validate that a hardened image actually resists a known technique.
- Network engineers: verify segmentation claims.
- Security practitioners: the primary toolset, governed by scope and reporting.
- Support staff: not a typical tool; knowing what it is prevents panic when a scan appears in the logs.

## Debian and RHEL differences

| Task | Debian family, including Kali | RHEL family |
|---|---|---|
| Package manager | `apt` | `dnf` |
| Release model | Rolling on Kali, fixed on Ubuntu and Debian stable | Fixed, with point releases |
| Default firewall | None active | firewalld active |
| Security module | AppArmor on Ubuntu, not enabled by default on Kali | SELinux enforcing |

## Exercises

**Beginner.** Install Kali in an isolated virtual machine, update it, and prove that it has no route to any host outside your lab network.

**Intermediate.** Compare the size of the Kali base container image with the size after installing three tools. Explain the difference in a sentence.

**Challenge.** Write a half-page scope statement for a test against your own lab: systems in scope, systems out of scope, time window, what you will record, and who has authorised it.

## Knowledge check

1. What does "rolling release" mean for reproducibility?
2. Why does Kali's base image lack most tools?
3. What network configuration keeps a lab machine off the physical network?
4. What must exist before any offensive technique is used?
5. Why is `command -v` preferred to `which` in a script?

## Summary and further reading

Kali is a Debian-based toolbox for authorised security work. Keep it isolated, install tools on demand, update before use, and snapshot before each exercise. The discipline that matters is scope: written authorisation, a defined target list, and a record of what you ran.

- Kali documentation: <https://www.kali.org/docs/>
- Kali downloads: <https://www.kali.org/get-kali/>
- Debian package management: <https://www.debian.org/doc/manuals/debian-faq/pkg-basics.en.html>

## Navigation

Previous: [Installing Rocky Linux](05-installing-rocky-linux.md)
Next: [WSL as a quick lab](07-wsl-as-a-quick-lab.md)
Module: [Module 00 overview](README.md)
