---
title: Processes, threads and states
module: 06
lesson: 05
difficulty: beginner
time: 25 minutes
prerequisites: [06-04]
---

# Processes, threads and states

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 06.04 |

## What you will be able to do

- Explain what a process is, what it owns, and what a thread shares.
- Read the `STAT` column and name the state of a process.
- Recognise zombies, orphans and uninterruptible sleep.
- Use PIDs and PPIDs to reconstruct a process tree.

## Why it matters

Every problem report is eventually about a process: high CPU, high memory, stuck, disappeared. The state column tells you which of those it is, and the difference between `R`, `S`, `D` and `Z` decides whether killing it will help.

## In plain language

A process is a running program with its own memory, open files and identity. Threads are several execution streams inside one process, sharing that memory.

A process that has finished but whose exit status has not been collected is a zombie; one whose parent died is an orphan, adopted by PID 1.

## Technically

A process owns: address space, file descriptors, credentials (UIDs), cgroup membership, and a PID. Threads share the address space and file descriptors but have their own stack and register state; Linux schedules threads, so the kernel's unit of scheduling is the task, not the process.

## Diagram

```mermaid
flowchart TD
    P[Parent process] --> C1[Child process]
    P --> C2[Child process]
    C2 --> G[Grandchild]
    C1 --> Z[Zombie awaiting wait]
    P --> S[Shared threads]
```

Processes form a tree; threads live inside one node.

## Commands

### States in practice

```bash
ps aux | head -4
ps -eo stat,comm | awk '{print $1}' | sort | uniq -c | sort -rn | head -5
```

```text
USER         PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND
root           1 22.7  0.1  24216 15460 ?        Ss   19:10   0:00 /sbin/init
root           2  0.0  0.0   3820  2524 ?        Sl   19:10   0:00 /init
root           3  0.0  0.0   3680  2220 ?        S    19:10   0:00 init-watcher
     59 S    (udev-worker)
      2 Ss+  bash
      2 Ss   systemd
      2 S    chronyd
      2 R+   sort
```

Line by line: the first block lists processes with their state. The second counts them by state string: most processes are `S`, sleeping; `Ss` is a session leader, `Ss+` is also in the foreground process group, `R+` is running in the foreground. `(udev-worker)` in parentheses is a kernel worker thread, which has no userspace command line.

### The tree

```bash
ps -ef --forest | head -6
```

```text
UID          PID    PPID  C STIME TTY          TIME CMD
root           1       0 22 19:10 ?        00:00:00 /sbin/init
root           2       1  0 19:10 ?        00:00:00 /init
root           3       2  0 19:10 ?        00:00:00  \_ init-watcher
root           7       2  0 19:10 ?        00:00:00  \_ plan9 --control-socket 7
```

Line by line: PPID is the parent. The indentation shows depth, which is how you find what started a process.

## Files and configuration

| Path | Contents |
|---|---|
| `/proc/<pid>/status` | State, UIDs, memory, threads |
| `/proc/<pid>/cmdline` | Arguments, NUL separated |
| `/proc/<pid>/fd/` | Open file descriptors |
| `/proc/<pid>/cgroup` | Which service it belongs to |
| `/proc/loadavg` | Load averages |

## Guided walkthrough

1. Start a process and read its state.

   ```bash
   sleep 120 & sleep 1; ps -o pid,stat,ni,cmd -p $!
   ```

2. Find its parent and siblings.

   ```bash
   ps -o pid,ppid,cmd --ppid 1 | head -5
   ```

3. Read a process's own view of itself.

   ```bash
   head -6 /proc/self/status
   ```

4. Create a zombie deliberately in a disposable VM.

   ```bash
   bash -c 'sleep 30 &' ; ps -eo stat,ppid,cmd | awk '$1 ~ /Z/'
   ```

## Common mistakes

### Killing a `D` state process does nothing

Cause: uninterruptible sleep, waiting on I/O; signals are not delivered until the syscall returns.

Fix: fix the I/O path. The process will exit or become killable when the device responds.

### Zombies accumulate

Cause: a parent is not calling `wait`.

Fix: the zombie is harmless but the parent is buggy; restart the parent. You cannot kill a zombie.

### Wrong process killed

Cause: `kill` by name with `pkill -f` matching too broadly.

Fix: check with `pgrep -a` first, then kill the specific PID.

## Security notes

- A process's environment can contain secrets; `/proc/<pid>/environ` is readable by the owner and root.
- Long-running processes with deleted binaries keep running; `ls -l /proc/<pid>/exe` shows `(deleted)`, a compromise indicator.
- Killing by pattern is a denial-of-service risk on a shared host.
- Cgroup membership tells you which service a process belongs to, which is how you attribute a stray process to a unit.

## Who uses this

- System administrators: process triage.
- DevOps engineers: container process trees and PID 1 behaviour.
- Network engineers: daemon processes on devices.
- Security practitioners: stray processes and deleted binaries.
- Support staff: "the application is hanging" is a state question.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `ps` | procps-ng | procps-ng |
| `pgrep` | procps-ng | procps-ng |
| `/proc` layout | same | same |

## Exercises

**Beginner.** List three processes in `S` state and one in `R`, and explain the difference.

**Intermediate.** Show a process's PID, PPID, state and cgroup, and name the service it belongs to.

**Challenge.** A process is in `D` state for ten minutes. Explain what signals would do, how you would confirm the cause, and why `kill -9` will not help.

## Knowledge check

1. What does a process own that a thread does not?
2. What does `S` mean in STAT?
3. What is a zombie?
4. What is an orphan?
5. Why can `D` state processes not be killed?

## Summary and further reading

Processes own memory, files and credentials; threads share them. STAT tells you whether a process is running, sleeping, waiting on I/O or dead-but-unreaped, and that decides what to do about it.

- `man 1 ps`, `man 5 proc`
- `man 2 wait`, `man 7 pthreads`

## Navigation

Previous: [systemd as PID 1](04-systemd-as-pid-1.md)
Next: [ps, top and htop](06-ps-top-and-htop.md)
Module: [Module 06 overview](README.md)
