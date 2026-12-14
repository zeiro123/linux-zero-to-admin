---
title: Third-party repositories and supply chain
module: 07
lesson: 09
difficulty: intermediate
time: 25 minutes
prerequisites: [07-08]
---

# Third-party repositories and supply chain

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 07.08 |

## What you will be able to do

- Assess the trust a third-party repository asks for.
- Recognise typosquatting and dependency confusion attempts.
- Review an install script before running it.
- Describe what SBOM and provenance give you, without overstating them.

## Why it matters

Every repository you add becomes a route to root on your machines, and every `curl | sh` is a script you agreed to run unseen. The distribution's patch process does not cover anything you brought in yourself, so the trust and the maintenance burden are yours.

This lesson is defensive: it is about reviewing, restricting and recording what you add.

## In plain language

Supply chain means everything between the person who wrote the code and the moment it runs on your server. Each handover is a place where something else could be substituted.

Your job is to know where the handovers are and to make each one verifiable.

## Technically

Trust boundaries in practice:

| Boundary | What is trusted |
|---|---|
| Upstream project | Source code, release tags |
| Vendor repository | Signed metadata and packages |
| Distribution | Its own build and patch process |
| Your mirror | Internal copies and rebuilds |

Attack patterns worth naming: typosquatting (a lookalike project or domain), dependency confusion (a public package shadowing an internal name), compromised maintainer accounts, and install scripts that fetch further code at run time.

Provenance and SBOMs record what went into a build and where it came from; they help you answer "am I affected" quickly, and they are only as good as the pipeline that produces them.

## Diagram

```mermaid
flowchart LR
    U[Upstream source] --> V[Vendor repo]
    V --> M[Your mirror]
    M --> H[Hosts]
    U -.->|compromise| X[Malicious package]
    X -.-> H
```

Each arrow is a trust decision you can verify or ignore.

## Commands

### Review before you trust

```bash
curl -fsSL -o /tmp/install.sh https://example.invalid/install.sh
sed -n '1,60p' /tmp/install.sh
sha256sum /tmp/install.sh
```

Line by line: download to a file, read it, hash it. Never pipe a remote script into a shell; the pipe form hides the review step and gives the script your privileges.

### Inspect what a package will do

```bash
dpkg -I pkg.deb | head -20
apt-get install --dry-run pkg 2>/dev/null | tail -10
rpm -qp --scripts pkg.rpm | head -20
```

Line by line: `dpkg -I` shows metadata; `--dry-run` shows what would be installed and removed; `rpm -qp --scripts` prints the maintainer scripts, which is where a malicious package would act.

### Inventory what you have added

```bash
ls /etc/apt/sources.list.d/
ls /etc/yum.repos.d/
rpm -q gpg-pubkey --qf '%{VERSION}-%{RELEASE}\n'
```

Line by line: every file is a trust you granted. Anything you cannot justify should be disabled and removed.

## Files and configuration

| Item | Purpose |
|---|---|
| `Signed-By=` / `gpgkey=` | Scope a key to one repository |
| `apt-get -s` | Simulate a transaction |
| `rpm -qp --scripts` | Print scriptlets |
| SBOM | Component inventory for a build |
| Provenance attestation | Record of how and where a build happened |

## Guided walkthrough

1. List every repository and key on a host.

   ```bash
   grep -rh '^URIs\|^deb ' /etc/apt/sources.list.d/ /etc/apt/sources.list 2>/dev/null | head -8
   dnf repolist --all 2>/dev/null | head -8
   ```

2. For each third-party entry, answer three questions: who runs it, what does it contain, who approved it.

3. Simulate adding a package from it before doing so.

   ```bash
   sudo apt-get install -s <package> 2>/dev/null | tail -8
   ```

4. Review any install script you were given.

   ```bash
   grep -nE 'curl|wget|chmod \+x|sudo|/etc/' /tmp/install.sh | head -10
   ```

## Common mistakes

### `curl ... | sudo sh`

Cause: it is the shortest instruction in every README.

Fix: download, read, verify the hash, then run. It costs one minute.

### A key imported system-wide for one repository

Cause: old instructions.

Fix: `Signed-By` per repository, key in `/etc/apt/keyrings/`.

### Internal package names left unclaimed publicly

Cause: nobody checks the public registries.

Fix: register or scope internal names; use explicit index configuration rather than implicit fallback.

### Trusting a package because it is popular

Cause: popularity is visible, provenance is not.

Fix: check the publisher, the signing key and the maintenance history.

## Security notes

- A third-party repository is root code execution by design; that is the whole point of a repository.
- Typosquatted domains are the most common path to a malicious "vendor" key; check the domain character by character.
- Maintainer-account compromise has hit widely used packages; pinning versions and reviewing diffs limits the blast radius.
- SBOMs speed up "are we affected" but do not prevent compromise; treat them as evidence, not control.
- Anything in this lesson must only be practised on systems you own or are authorised to test.

## Who uses this

- System administrators: repository hygiene and approvals.
- DevOps engineers: artefact provenance and pinned dependencies.
- Network engineers: vendor firmware sources.
- Security practitioners: supply-chain review and incident scoping.
- Support staff: "the vendor told us to run this" is where review starts.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Simulate install | `apt-get -s` | `dnf --assumeno` |
| Inspect package | `dpkg -I` | `rpm -qpi`, `rpm -qp --scripts` |
| Key scope | `Signed-By=` | `gpgkey=` per repo |
| Metadata | `DEBIAN/control` | headers and `.spec` |

## Exercises

**Beginner.** List the repositories configured on your system and mark each as distribution or third-party.

**Intermediate.** Download an install script from a project you trust, review it, and state three things you checked.

**Challenge.** Write an approval checklist for adding a third-party repository to production, covering owner, key scope, contents, update cadence and removal plan.

## Knowledge check

1. What does adding a repository grant?
2. What is typosquatting?
3. Why is `curl | sh` risky?
4. What does an SBOM tell you?
5. How do you scope a key to one repository?

## Summary and further reading

Every repository and install script is a trust decision. Scope keys, read scripts, pin versions, record approvals, and remove what you no longer need.

- `man 5 sources.list`, `man 8 apt-get`, `man 8 rpm` (`--scripts`)
- `man 5 dnf.conf`

## Navigation

Previous: [Patching and update strategy](08-patching-and-update-strategy.md)
Next: [Module 08: Storage](../08-storage/README.md)
Module: [Module 07 overview](README.md)
