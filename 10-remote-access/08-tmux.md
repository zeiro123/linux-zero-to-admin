---
title: tmux
module: 10
lesson: 08
difficulty: beginner
time: 25 minutes
prerequisites: [10-07]
---

# tmux

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 25 minutes |
| Prerequisites | Lesson 10.07 |

## What you will be able to do

- Create, detach and reattach a session that survives a dropped connection.
- Work with windows and panes without a mouse.
- Read a pane's content from the command line, which makes output scriptable.
- Configure the few settings that make tmux pleasant.

## Why it matters

A long-running command started in an SSH session dies with the connection; a tmux session does not. That is the whole reason it exists, and it converts "the migration failed at 90 percent because my laptop slept" into a non-event.

## In plain language

tmux runs a server that holds sessions. Your terminal attaches to a session; when the terminal goes away, the session keeps running.

## Technically

The tmux server keeps sessions; each session has windows; each window has panes. The default prefix is `Ctrl-b`. Detach is `Ctrl-b d`, and `tmux attach` returns.

`tmux new-session -d` creates a detached session, which is how you start work from a script. `tmux capture-pane -p` prints a pane's visible content, which is useful for automation and for checking what a command actually printed.

## Diagram

```mermaid
flowchart LR
    T1[terminal 1] --> S[tmux server]
    S --> W["session: window, panes"]
    T2[terminal 2 reattach] --> S
```

The session outlives any single terminal.

## Commands

### Sessions from the command line

```bash
tmux new-session -d -s lab 'top -b -n 1; sleep 300'
tmux ls
tmux capture-pane -t lab -p | head -4
```

```text
lab: 1 windows (created Mon Dec 14 07:40:45 2026)
top - 07:40:45 up  5:55,  0 users,  load average: 0.39, 0.21, 0.27
Tasks:  13 total,   1 running,  12 sleeping,   0 stopped,   0 zombie
%Cpu(s):  0.0 us,  0.0 sy,  0.0 ni,100.0 id,  0.0 wa,  0.0 hi,  0.0 si,  0.0 st
```

Line by line: `-d` starts it detached; `ls` shows one window; `capture-pane -p` prints what the pane displays, which is how you verify a detached job without attaching. This is also the mechanism behind automated checks of interactive programs.

### Lifecycle

```bash
tmux has-session -t lab && echo "session alive"
tmux kill-session -t lab && echo "session killed"
```

Line by line: `has-session` exits 0 while the session exists, which is how a script checks whether work is already running. `kill-session` ends the panes with it; anything they were running stops, so treat it like killing a process group.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.tmux.conf` | Configuration |
| `tmux list-sessions` | Sessions |
| `tmux list-windows -a` | Windows in all sessions |
| `Ctrl-b d` | Detach |
| `Ctrl-b "` / `%` | Split panes |

## Guided walkthrough

1. Start a detached session running a long job.

   ```bash
   tmux new-session -d -s migrate 'sleep 600; echo done > /tmp/migrate.done'
   tmux ls
   ```

2. Detach and reattach as a real user would.

   ```bash
   tmux attach -t migrate      # then Ctrl-b d to leave it running
   ```

3. Read progress without attaching.

   ```bash
   tmux capture-pane -t migrate -p | tail -5
   ```

4. Add a sensible configuration.

   ```text
   set -g mouse on
   set -g history-limit 10000
   set -g base-index 1
   setw -g pane-base-index 1
   bind | split-window -h
   bind - split-window -v
   ```

## Common mistakes

### Starting the job without tmux

Cause: it is only a long command.

Fix: `tmux new -s work`, then run it inside. `nohup` protects against the hangup signal but not against a reboot, a killed process group, or a shell that exits with the job still attached to it.

### Detached session holding a lock file

Cause: it keeps running invisible.

Fix: `tmux ls` before assuming a job is not running; `capture-pane` to see its state.

### Panes resized to nothing

Cause: the terminal is too small for the layout.

Fix: `Ctrl-b` then `space` cycles layouts, or resize the terminal.

### Copy mode confusion

Cause: the mouse does not select text as expected.

Fix: `Ctrl-b [` enters copy mode; with `mouse on`, dragging copies to the system clipboard only if your terminal supports it.

## Security notes

- The tmux server is per-user; other users cannot attach to your sessions, but root can.
- A detached session keeps credentials and environment variables live, sometimes for weeks.
- Pane content includes anything printed, including secrets; `capture-pane` writes it wherever you redirect it.
- `sudo` inside tmux keeps the timestamp alive while the session does, which extends the window in which a compromised session can act as root.

## Who uses this

- System administrators: long maintenance jobs.
- DevOps engineers: debugging sessions across reconnects.
- Network engineers: console sessions on unstable links.
- Security practitioners: examining live state without losing it.
- Support staff: watching a process that takes an hour.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Package | `tmux` | `tmux` |
| Alternative | `screen` | `screen` |
| Default config | `~/.tmux.conf` | `~/.tmux.conf` |

## Exercises

**Beginner.** Start a detached session, list it, capture its output, and kill it.

**Intermediate.** Run a five-minute job in a session, detach, reattach, and prove the job continued.

**Challenge.** Write a script that refuses to start a second copy of a job by checking `tmux has-session`, and explain why that is weaker than a lock file.

## Knowledge check

1. What survives a dropped connection, and what does not?
2. What does `-d` do?
3. What does `capture-pane -p` show?
4. Which command checks whether a session exists?
5. Why is `sudo` inside tmux a longer-lived risk?

## Summary and further reading

tmux keeps work alive across disconnects and makes pane output readable from a script. Start detached, detach with the prefix, and check state without attaching.

- `man 1 tmux`
- `man 1 screen` for the older alternative

## Navigation

Previous: [Tunnels and port forwarding](07-tunnels-and-port-forwarding.md)
Next: [Module 11: Shell scripting](../11-shell-scripting/README.md)
Module: [Module 10 overview](README.md)
