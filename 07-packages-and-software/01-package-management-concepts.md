---
title: Package management concepts
module: 07
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: [06-14]
---

# Package management concepts

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Module 06 |

## What you will be able to do

- Explain what a package contains beyond the files it installs.
- Describe what the local database records and why it matters.
- Explain dependencies and the difference between a missing and a conflicting one.
- Say why mixing sources breaks systems.

## Why it matters

Software installed by a package manager is knowable: you can list it, verify it, upgrade it and remove it cleanly. Software installed by copying files is none of those things, which is why an unmanaged binary becomes an invisible risk.

Everything else in this module is a variation on that distinction.

## In plain language

A package is a compressed archive of files plus a manifest: what it is, what version, what it needs, what it provides.

The package manager is the program that reads the manifest, resolves what is missing, unpacks the files, and writes a record so it can do all of that again later in reverse.

## Technically

A package carries:

- **payload**: the files, with ownership and modes
- **metadata**: name, version, release, architecture, licence, description
- **dependencies**: what must be present, in what version range
- **provides/conflicts/obsoletes**: what it satisfies and what it cannot coexist with
- **scripts**: pre-install, post-install, pre-remove, post-remove
- **signatures**: who built it, verifiable against a key

The local database records installed packages, their files, and their states. On Debian that is `/var/lib/dpkg/status` and `/var/lib/dpkg/info/`; on RHEL it is an RPM database under `/var/lib/rpm` (a sqlite file on modern releases). A package manager that loses its database knows nothing, even though the files are still on disk.

## Diagram

```mermaid
flowchart LR
    R[Repository] --> M[Metadata index]
    M --> S[Resolve dependencies]
    P[Package file] --> S
    S --> I[Install payload]
    I --> D[(Local database)]
    D --> Q[Query, verify, remove, upgrade]
```

The database is what makes the package manageable rather than merely present.

## Commands

### Counting what is installed

```bash
dpkg-query -W | wc -l
```

```text
182
```

```bash
rpm -qa | wc -l
```

```text
139
```

Line by line: a minimal Ubuntu image with a toolchain installed reports 182 packages; a minimal Rocky image reports 139. The number is a fingerprint of the image, and a sudden change is worth explaining.

### Reading metadata

```bash
dpkg -s bc | head -6
```

```text
Package: bc
Status: install ok installed
Priority: standard
Section: math
Installed-Size: 211
Maintainer: Ubuntu Developers <ubuntu-devel-discuss@lists.ubuntu.com>
```

Line by line: `Status` is the important field: `install ok installed` means present and configured. Anything else, such as `deinstall ok config-files`, means the files are gone but the record remains.

## Files and configuration

| Path | Purpose |
|---|---|
| `/var/lib/dpkg/status` | Debian package database |
| `/var/lib/dpkg/info/` | File lists and maintainer scripts |
| `/var/lib/rpm/` | RPM database |
| `/etc/apt/sources.list.d/` | Debian repositories |
| `/etc/yum.repos.d/` | RHEL repositories |
| `/var/cache/apt/archives/` | Downloaded `.deb` files |
| `/var/cache/dnf/` | Downloaded RPMs and metadata |

## Guided walkthrough

1. Count installed packages on each family you have.

   ```bash
   dpkg-query -W | wc -l 2>/dev/null; rpm -qa | wc -l 2>/dev/null
   ```

2. Pick one package and read everything known about it.

   ```bash
   dpkg -s coreutils | head -8 2>/dev/null || rpm -qi coreutils | head -8
   ```

3. Show what it owns.

   ```bash
   dpkg -L coreutils | head -5 2>/dev/null || rpm -ql coreutils | head -5
   ```

4. Show the repository it came from.

   ```bash
   apt-cache policy coreutils 2>/dev/null | head -5 || dnf -q info coreutils | head -5
   ```

## Common mistakes

### Assuming a file on disk means a package is installed

Cause: `ls` finds the binary.

Fix: ask the database; `dpkg -S /path` or `rpm -qf /path` names the owner, and no answer means it was not installed by a package.

### Mixing distribution and third-party builds of the same library

Cause: a vendor ships its own `.deb` or `.rpm` with the same name.

Fix: never let two sources own the same file. Choose one source per package and pin it.

### Deleting files instead of removing packages

Cause: removal feels heavier than `rm`.

Fix: the database will still claim the package is installed and upgrades will fail or "restore" files. Remove through the package manager.

### `apt upgrade` on a system with held packages

Cause: holds are silent.

Fix: `apt-mark showhold`; a held package is skipped without an error in normal output.

## Security notes

- Package signatures are the reason to use repositories rather than downloaded files; both apt and dnf refuse unsigned packages by default.
- Maintainer scripts run as root. A package from an untrusted source is root code execution with a friendly interface.
- The database tells you what changed: an unexpected new package is a compromise indicator.
- Removing a package does not always remove its configuration; `purge` and `dnf remove` behaviour differ and matter for secrets left in `/etc`.

## Who uses this

- System administrators: knowing what is installed and why.
- DevOps engineers: image size and reproducibility.
- Network engineers: appliance software inventories.
- Security practitioners: inventory is the first control in every framework.
- Support staff: "is this installed" has one correct answer.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Tool | `dpkg`, `apt` | `rpm`, `dnf` |
| Database | `/var/lib/dpkg` | `/var/lib/rpm` |
| Package file | `.deb` | `.rpm` |
| Metadata format | control file | spec-derived headers |

## Exercises

**Beginner.** Count installed packages and name the field that shows a package is fully installed.

**Intermediate.** For one installed package, show its metadata, its files, and the repository it came from.

**Challenge.** Explain what the package database would lose if it were deleted while all files remained, and name three operations that would then fail.

## Knowledge check

1. What does a package contain besides files?
2. What does the local database record?
3. What is a dependency conflict?
4. Why does mixing sources break systems?
5. What does `deinstall ok config-files` mean?

## Summary and further reading

A package is payload plus metadata plus scripts, and the local database is what makes it manageable. Inventory first, then act.

- `man 1 dpkg`, `man 5 deb-control`, `man 8 rpm`
- `man 5 apt_preferences`

## Navigation

Previous: [Module 06 overview](../06-processes-and-boot/README.md)
Next: [apt and dpkg](02-apt-and-dpkg.md)
Module: [Module 07 overview](README.md)
