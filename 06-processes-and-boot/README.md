# Module 06: Processes and boot

Follow a machine from power-on to a login prompt, then learn to observe and control everything running inside it.

## Objectives

By the end of this module you can:

- Describe each stage of boot and diagnose which one failed.
- Read and write systemd units, timers and targets.
- Interpret process states, signals and priorities.
- Find the cause of a failure in the journal rather than guessing.

## Prerequisites

- Module 05

## Time

About 15 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [Firmware, UEFI and POST](01-firmware-uefi-and-post.md) | POST, boot entries, Secure Boot |
| 02 | [Bootloaders and GRUB](02-bootloader-and-grub.md) | generated config, kernel parameters, recovery |
| 03 | [The kernel and initramfs](03-kernel-and-initramfs.md) | modules, archive contents, root mounting |
| 04 | [systemd as PID 1](04-systemd-as-pid-1.md) | units, targets, system state |
| 05 | [Processes, threads and states](05-processes-threads-and-states.md) | STAT, zombies, orphans, trees |
| 06 | [ps, top and htop](06-ps-top-and-htop.md) | snapshots, load average, CPU and memory |
| 07 | [Signals and kill](07-signals-and-kill.md) | TERM, KILL, HUP, escalation |
| 08 | [Jobs and terminal control](08-jobs-and-terminal-control.md) | fg, bg, nohup, setsid, disown |
| 09 | [nice and renice](09-nice-and-renice.md) | priority, and why it is not a limit |
| 10 | [Units and targets](10-units-and-targets.md) | unit types, dependencies, boot targets |
| 11 | [Writing a systemd service](11-writing-a-systemd-service.md) | Type=, restart, hardening |
| 12 | [systemd timers](12-systemd-timers.md) | OnCalendar, persistence, validation |
| 13 | [journalctl](13-journalctl.md) | filters, boots, persistence |
| 14 | [rsyslog and logrotate](14-rsyslog-and-logrotate.md) | facilities, rotation, forwarding |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Map your own boot](labs/lab-01-map-the-boot.md) | evidence-based boot documentation |
| [Lab 02: Write and harden a service](labs/lab-02-write-a-service.md) | a real unit with restart and hardening |
| [Lab 03: Signal workshop](labs/lab-03-signal-workshop.md) | catchable versus uncatchable signals |
| [Lab 04: Recover a failed service](labs/lab-04-recover-a-failed-service.md) | diagnosis from status and journal |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 07: Packages and software](../07-packages-and-software/README.md). Feeds projects 01 and 06.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
