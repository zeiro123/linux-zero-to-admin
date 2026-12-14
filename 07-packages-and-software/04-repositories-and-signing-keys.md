---
title: Repositories and signing keys
module: 07
lesson: 04
difficulty: intermediate
time: 30 minutes
prerequisites: [07-03]
---

# Repositories and signing keys

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 07.03 |

## What you will be able to do

- Read a modern Debian `deb822` sources file and a `.repo` file.
- Explain what a signing key actually guarantees.
- Add a third-party repository with its key properly isolated.
- Pin or disable a repository without breaking updates.

## Why it matters

A repository is a trust relationship: everything it serves can become root on your machine. Adding one is therefore a security decision, not a convenience.

Most supply-chain incidents on Linux begin with a repository added with a copy-pasted command and a key imported without inspection.

## In plain language

A repository is a web server with a catalogue of packages and a signature over that catalogue. The key says "this catalogue really came from them".

If you trust the key, you trust every package it signs, including future ones.

## Technically

Debian traditionally used one-line `sources.list` entries; current releases use `deb822` `.sources` files with `Types`, `URIs`, `Suites`, `Components` and `Signed-By`.

RHEL uses `/etc/yum.repos.d/*.repo` with `baseurl` or `mirrorlist`, `gpgcheck=1` and `gpgkey=`.

`Signed-By` (Debian) and `gpgkey=` (RHEL) scope a key to that repository. A key imported into the global trusted set can sign anything, which is why per-repository keys in `/etc/apt/keyrings/` are the modern practice.

## Diagram

```mermaid
flowchart LR
    K[Signing key] --> S[Signs catalogue]
    S --> R[Repository]
    R --> A[apt or dnf]
    K --> V{Verify}
    V -->|valid| I[Install]
    V -->|invalid| X[Refuse]
```

One key, one repository, verified on every transaction.

## Commands

### The Debian format in practice

```bash
grep -vE '^\s*#|^\s*$' /etc/apt/sources.list.d/ubuntu.sources | head -12
```

```text
Types: deb
URIs: http://archive.ubuntu.com/ubuntu/
Suites: resolute resolute-updates resolute-backports
Components: main universe restricted multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
Types: deb
URIs: http://security.ubuntu.com/ubuntu/
Suites: resolute-security
Components: main universe restricted multiverse
Signed-By: /usr/share/keyrings/ubuntu-archive-keyring.gpg
```

Line by line: `Types: deb` means binary packages (add `deb-src` for source); `URIs` is the mirror; `Suites` names the release and its update pockets; `Components` selects sections; `Signed-By` scopes the key to this entry. Two stanzas: one archive, one security. That separation is deliberate, and merging them is a common mistake.

### Keys on each family

```bash
ls /etc/apt/trusted.gpg.d | head -3
rpm -q gpg-pubkey --qf '%{VERSION}-%{RELEASE}\n' | head -3
```

```text
ubuntu-keyring-2012-cdimage.gpg
ubuntu-keyring-2018-archive.gpg
6fedfc85-682ae1a9
2ebba43f-6a7b0932
```

Line by line: Debian keeps keyring files, with the archive key separate from the CD image key; RHEL stores imported keys as pseudo-packages named `gpg-pubkey`, each with a version and release derived from the key. Listing them tells you which third parties you have trusted.

### Repository files on RHEL

```bash
ls /etc/yum.repos.d
```

```text
rocky-addons.repo
rocky-devel.repo
rocky-extras.repo
rocky-security.repo
rocky.repo
```

Line by line: one file per repository group, which is also how you disable one: `enabled=0` in the file, or `dnf config-manager --set-disabled <id>`.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/apt/sources.list.d/*.sources` | deb822 definitions |
| `/etc/apt/sources.list` | Legacy one-line format |
| `/etc/apt/keyrings/` | Third-party keys, recommended |
| `/etc/apt/preferences.d/` | Pinning |
| `/etc/yum.repos.d/*.repo` | RHEL repositories |
| `/etc/pki/rpm-gpg/` | RPM signing keys |

## Guided walkthrough

1. Read the current definitions on your system.

   ```bash
   grep -rvE '^\s*#|^\s*$' /etc/apt/sources.list.d/ 2>/dev/null | head -8
   ls /etc/yum.repos.d 2>/dev/null
   ```

2. Add a third-party key the modern way, in a lab VM.

   ```bash
   sudo install -d -m 0755 /etc/apt/keyrings
   curl -fsSL https://example.invalid/key.asc | sudo gpg --dearmor -o /etc/apt/keyrings/example.gpg
   ```

3. Reference it narrowly.

   ```text
   Types: deb
   URIs: https://example.invalid/apt
   Suites: stable
   Components: main
   Signed-By: /etc/apt/keyrings/example.gpg
   ```

4. Disable a repository without deleting it.

   ```bash
   sudo sed -i 's/^Enabled:.*/Enabled: no/' /etc/apt/sources.list.d/example.sources
   ```

## Common mistakes

### Key imported globally, then used for one repository

Cause: copy-pasted `apt-key add` instructions from an old tutorial.

Fix: `Signed-By` in the `.sources` file and the key under `/etc/apt/keyrings/`.

### Merging the security pocket into the main suite

Cause: the entries look interchangeable.

Fix: keep the security suite as its own stanza so security updates are never accidentally disabled with the archive.

### `enabled=0` forgotten

Cause: disabled for a test and never re-enabled.

Fix: `dnf repolist --all` shows disabled repositories.

### Pinning by package name only

Cause: `Pin-Priority` looks like it covers everything.

Fix: pin by origin or suite as well; a package pin can be satisfied by another repository.

## Security notes

- A repository key is a root-equivalent trust anchor: anyone with that key can ship a package that runs as root.
- Never pipe a key download straight into `apt-key` or a shell; download, inspect, then install.
- `gpgcheck=0` or `trusted=yes` disables the only authenticity control in the chain.
- Remove unused repositories and keys: an abandoned vendor key is a permanent backdoor if the vendor's infrastructure is compromised.

## Who uses this

- System administrators: repository hygiene.
- DevOps engineers: internal repositories and signed artefacts.
- Network engineers: appliance update feeds.
- Security practitioners: trust anchors and supply chain.
- Support staff: "the package is not found" is usually a repository problem.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Format | deb822 `.sources` | `.repo` files |
| Key reference | `Signed-By=` | `gpgkey=` |
| Disable | `Enabled: no` | `enabled=0` |
| Priority | `Pin-Priority` | `priority=` on repo, or `dnf` plugin |

## Exercises

**Beginner.** Print the effective fields of your repository definitions and name the signing key used.

**Intermediate.** List all trusted keys on the system and identify which are third-party.

**Challenge.** Add an internal repository with a key scoped to it, pin it above the distribution, and explain the risk of that pin.

## Knowledge check

1. What does a repository key sign?
2. What does `Signed-By` scope?
3. Why keep security and archive pockets separate?
4. How do you disable a repository without deleting it?
5. Why is a global key import dangerous?

## Summary and further reading

Repositories are trust relationships. Read the definition, scope the key, keep pockets separate, and remove what you no longer use.

- `man 5 sources.list`, `man 5 deb822`
- `man 5 dnf.conf`, `man 8 dnf-config-manager`

## Navigation

Previous: [dnf and rpm](03-dnf-and-rpm.md)
Next: [snap and flatpak](05-snap-and-flatpak.md)
Module: [Module 07 overview](README.md)
