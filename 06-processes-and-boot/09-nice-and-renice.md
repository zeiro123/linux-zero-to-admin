---
title: nice and renice
module: 06
lesson: 09
difficulty: beginner
time: 20 minutes
prerequisites: [06-08]
---

# nice and renice

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | Lesson 06.08 |

## What you will be able to do

- Explain the nice value range and which direction is "polite".
- Start a process at lower priority and change it afterwards.
- Explain why nice is not a CPU limit or a guarantee.
- Use cgroups where a real limit is required.

## Why it matters

A backup job that saturates the CPU on a production server is a scheduling problem, not a capacity problem. Lowering its priority lets it run to completion without starving interactive work.

Understanding that nice is advice, not enforcement, prevents the opposite mistake: assuming a niced process cannot hurt you.

## In plain language

Nice is politeness. A higher nice value means the process steps back and lets others go first. Negative values mean the opposite: it takes priority.

Only root may lower a nice value below zero.

## Technically

The nice value ranges from -20 (highest priority) to 19 (lowest), default 0. It contributes to the scheduler's weight: each step of 1 changes CPU share by roughly a factor of 1.25, so -20 versus 19 is a large difference in weight, not in time.

nice is not a cap. With an idle CPU, a niced process uses all of it; with contention, it yields. For hard limits use `cpu.max` in cgroups, `systemd`'s `CPUQuota=`, or `cpulimit`.

## Diagram

```mermaid
flowchart LR
    N["-20 highest"] --> Z["0 default"]
    Z --> P["19 lowest"]
    P --> Y[Yields under contention]
    P -.->|no cap| C[Still uses an idle CPU]
```

Higher number, lower priority, no ceiling.

## Commands

### Starting niced

```bash
nice -n 10 sleep 60 &
ps -o pid,ni,cmd -p $!
renice -n 15 -p $! > /dev/null
ps -o pid,ni,cmd -p $!
```

```text
    PID  NI CMD
    500   0 nice -n 10 sleep 60
    PID  NI CMD
    500  15 sleep 60
```

Line by line: the first snapshot caught the `nice` wrapper, whose own priority is still 0; after `renice -n 15`, the running command reports `NI` 15. This is a real quirk of reading too early, and it is why you check the priority of the process you care about, not of the command you typed.

### Reading priorities

```bash
ps -eo pid,ni,pri,cmd --sort=-ni | head -5
```

Line by line: `NI` is the nice value; `PRI` is the kernel's priority derived from it. Sorting by `-ni` puts the most polite first.

## Files and configuration

| Item | Meaning |
|---|---|
| Range | -20 to 19 |
| Default | 0 |
| `nice -n N cmd` | Start at N |
| `renice -n N -p PID` | Change |
| `renice -n N -u user` | All of a user's processes |
| `CPUQuota=` in systemd | Real CPU limit |

## Guided walkthrough

1. Start a CPU-heavy job politely.

   ```bash
   nice -n 19 sh -c 'while :; do :; done' & load=$!
   ps -o pid,ni,pcpu,cmd -p $load
   ```

2. Raise its priority back, as root only.

   ```bash
   sudo renice -n 0 -p $load; ps -o pid,ni -p $load
   ```

3. Stop it.

   ```bash
   kill $load
   ```

4. Set a real limit with a transient unit instead.

   ```bash
   systemd-run --unit=cpu-capped --property=CPUQuota=20% sleep 30 2>/dev/null || echo "systemd-run not available here"
   ```

## Common mistakes

### Expecting a niced job to stay below a fixed amount of CPU

Cause: nice is relative weight, not a quota.

Fix: use `CPUQuota=` or cgroup `cpu.max`.

### `renice: failed to set priority for 123: Permission denied`

Cause: a non-root user raising priority (lowering the number).

Fix: root does it; a user may only increase niceness.

### Nice value seems to have no effect on a single-core VM

Cause: with one runnable task there is nothing to yield to.

Fix: nice matters under contention by definition.

## Security notes

- A user cannot raise their own priority; `CAP_SYS_NICE` can, so its holders are privileged.
- A very nice process still consumes memory and I/O; priority does not bound resources.
- Attackers sometimes use nice to make mining or scanning less noticeable in `top`.
- cgroups bound CPU, memory and I/O; nice only reorders.

## Who uses this

- System administrators: backups and batch jobs alongside interactive work.
- DevOps engineers: batch workers and noisy-neighbour control.
- Network engineers: monitoring agents on busy hosts.
- Security practitioners: noticing deliberately deprioritised processes.
- Support staff: "the backup slows the server every night" is a nice question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `nice` | coreutils | coreutils |
| `renice` | util-linux | util-linux |
| Default service nice | 0 | 0 |

## Exercises

**Beginner.** Start a process with nice 10 and prove the value.

**Intermediate.** Show that a non-root user cannot lower the nice value, and explain the error.

**Challenge.** A nightly database backup must complete within four hours but must not slow interactive users. Write the priority and quota settings you would use, and say why nice alone is insufficient.

## Knowledge check

1. What are the nice limits?
2. Which direction is higher priority?
3. Who may lower a nice value?
4. Why is nice not a limit?
5. What bounds CPU properly?

## Summary and further reading

nice adjusts relative scheduling weight from -20 to 19 and only matters under contention. Root may raise priority; cgroups enforce limits, nice does not.

- `man 1 nice`, `man 1 renice`, `man 7 sched`
- `man 5 systemd.resource-control`

## Navigation

Previous: [Jobs and terminal control](08-jobs-and-terminal-control.md)
Next: [Units and targets](10-units-and-targets.md)
Module: [Module 06 overview](README.md)
