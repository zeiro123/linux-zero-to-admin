# Module 07: Packages and software

Install, verify, update and remove software on both distribution families, and understand where that software came from.

## Objectives

By the end of this module you can:

- Explain packages, metadata, dependencies and the local database.
- Work fluently with apt/dpkg and dnf/rpm.
- Read repository definitions and handle signing keys safely.
- Build a package, or recognise why you should not install from source.

## Prerequisites

- Module 06

## Time

About 13 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [Package management concepts](01-package-management-concepts.md) | metadata, dependencies, database, mixing sources |
| 02 | [apt and dpkg](02-apt-and-dpkg.md) | update versus upgrade, holds, states, repair |
| 03 | [dnf and rpm](03-dnf-and-rpm.md) | transactions, history, verification, streams |
| 04 | [Repositories and signing keys](04-repositories-and-signing-keys.md) | deb822, `.repo`, key scoping, pinning |
| 05 | [snap and flatpak](05-snap-and-flatpak.md) | sandboxed packaging, channels, trade-offs |
| 06 | [Building from source](06-building-from-source.md) | configure, make, DESTDIR, invisible installs |
| 07 | [Building deb and rpm packages](07-building-deb-and-rpm-packages.md) | control files, specs, builds, signing |
| 08 | [Patching and update strategy](08-patching-and-update-strategy.md) | security versus features, restart detection |
| 09 | [Third-party repositories and supply chain](09-third-party-repositories-and-supply-chain.md) | trust boundaries, typosquatting, SBOM |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Install, verify and remove](labs/lab-01-install-and-verify.md) | an evidence trail for one package |
| [Lab 02: Add a repository and its key safely](labs/lab-02-add-a-third-party-repository.md) | scoped key, pin, clean removal |
| [Lab 03: Build a small package](labs/lab-03-build-a-package.md) | deb and rpm from a staged tree |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 08: Storage](../08-storage/README.md). Feeds projects 02 and 09.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
