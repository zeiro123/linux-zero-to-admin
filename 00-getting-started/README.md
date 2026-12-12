# Module 00: Getting started

Set up a safe, disposable lab. Nothing here teaches Linux itself; it makes every later module possible.

## Objectives

By the end of this module you can:

- Build a disposable lab in a virtual machine, WSL or a container.
- Verify an installer image before booting it, and explain what the check proves.
- Install Ubuntu Server 26.04 LTS, Rocky Linux 10 and Kali in isolation.
- Snapshot and roll back a machine in seconds.

## Prerequisites

- None. This is the entry point.

## Time

About 15 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [How to use this repository](01-how-to-use-this-repository.md) | reading order; module anatomy; lessons, labs, exercises and solutions |
| 02 | [What a lab is and why you need one](02-what-a-lab-is-and-why-you-need-one.md) | disposable versus production; blast radius; snapshots |
| 03 | [Installing VirtualBox](03-installing-virtualbox.md) | host requirements; installer verification; extension pack licence |
| 04 | [Installing Ubuntu Server 26.04 LTS](04-installing-ubuntu-server.md) | ISO and checksum; installer walkthrough; partitioning choices |
| 05 | [Installing Rocky Linux 10](05-installing-rocky-linux.md) | ISO and checksum; installer; a subscription-free RHEL-compatible lab |
| 06 | [Installing Kali Linux](06-installing-kali-linux.md) | when Kali is appropriate; installer; default account policy |
| 07 | [WSL as a quick lab](07-wsl-as-a-quick-lab.md) | WSL2 architecture; installing a distribution; systemd support |
| 08 | [Containers as a throwaway lab](08-containers-as-a-lab.md) | container versus virtual machine; docker run basics; bind mounts |
| 09 | [Cloud instances and cost safety](09-cloud-instances-and-cost-safety.md) | shared responsibility; cost controls; key pairs; destroy and verify |
| 10 | [Snapshots, clones and lab recovery](10-snapshots-clones-and-lab-recovery.md) | snapshot versus clone versus export; naming; reset script |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Install your first virtual machine](labs/lab-01-install-your-first-vm.md) | see the lab for the scenario |
| [Lab 02: Build the Debian and RHEL-family pair](labs/lab-02-build-the-distribution-pair.md) | see the lab for the scenario |
| [Lab 03: Snapshot and rollback drill](labs/lab-03-snapshot-and-rollback-drill.md) | see the lab for the scenario |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 01: Linux foundations](../01-linux-foundations/README.md). Feeds every project.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
