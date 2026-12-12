---
title: sudo and sudoers
module: 04
lesson: 08
difficulty: intermediate
time: 30 minutes
prerequisites: [04-07]
---

# sudo and sudoers

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 04.07 |

## What you will be able to do

- Explain how sudo decides whether a command may run.
- Write a narrow rule in `/etc/sudoers.d/` and validate it.
- Read a user's effective permissions with `sudo -l`.
- Recognise the rules that quietly grant root.

## Why it matters

Sudo is the main mechanism for delegated privilege on Linux, and its configuration file is where least privilege is either implemented or abandoned. A single line ending in `ALL` turns a support account into root.

Every privileged action sudo permits is logged, which makes it both a control and an audit source during an incident.

## In plain language

Sudo is a doorman with a list. You ask to run one command as someone else; the doorman checks the list, asks for your password if configured, and either runs it or refuses.

The list is `/etc/sudoers`, and the doorman is the `sudo` program.

## Technically

`sudo` reads `/etc/sudoers` and every file in `/etc/sudoers.d/`, matching rules in order: the last match wins, and `!` negates. A rule has the form:

```text
user host = (runas) [NOPASSWD:] command
```

Commands may be fully qualified paths with arguments; `ALL` means every command. Aliases group users, hosts and commands. `Defaults` lines change behaviour, such as `timestamp_timeout` or `requiretty`.

Sudo authenticates the invoking user, not the target, and caches the result for a few minutes. It logs to syslog or the journal, including the command and the user.

## Diagram

```mermaid
flowchart LR
    U[User runs sudo cmd] --> A{Authenticate user}
    A -->|fail| D[Deny]
    A -->|pass| R[Read sudoers and sudoers.d]
    R --> M{Last matching rule allows?}
    M -->|no| D
    M -->|yes| X[Run as target, log it]
```

Authentication first, policy second, logging always.

## Commands

### Checking the configuration

```bash
visudo -c
```

```text
/etc/sudoers: parsed OK
```

Line by line: `-c` checks syntax without editing. Always run it after changing anything, because a broken sudoers file can lock every administrator out of privilege escalation.

### A narrow rule

```bash
echo 'alice ALL=(ALL) NOPASSWD: /usr/bin/id' | sudo tee /etc/sudoers.d/90-alice-lab
sudo chmod 440 /etc/sudoers.d/90-alice-lab
sudo visudo -c
```

Line by line: the rule allows alice to run exactly `/usr/bin/id` as anyone, without a password. `440` is required: sudo refuses files that are group or world writable. The `90-` prefix orders the file.

### Reading effective permissions

```bash
su - alice -c 'sudo -n -l'
```

```text
User alice may run the following commands on 3a9140ddc92b:
    (ALL : ALL) ALL
    (ALL) NOPASSWD: /usr/bin/id
```

Line by line: two rules apply. The first comes from membership of the `sudo` group, which grants everything; the second is the narrow file. `-n` means "never prompt", which makes the command usable in a script and proves whether a password would be required.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/sudoers` | Main policy |
| `/etc/sudoers.d/` | Drop-in files, included by the main file |
| `/etc/sudo.conf` | Plugin and logging configuration |
| `/var/log/auth.log`, `/var/log/secure` | Where sudo records attempts |

## Guided walkthrough

1. Validate the policy.

   ```bash
   sudo visudo -c
   ```

2. Show your own effective permissions.

   ```bash
   sudo -l
   ```

3. Create a narrow rule for a throwaway user, then test it, including a command it does not permit.

   ```bash
   sudo sh -c "echo 'labuser ALL=(ALL) NOPASSWD: /usr/bin/id' > /etc/sudoers.d/90-labuser"
   sudo chmod 440 /etc/sudoers.d/90-labuser
   sudo visudo -c
   sudo -u labuser sudo -n /usr/bin/id
   sudo -u labuser sudo -n /usr/bin/whoami
   ```

4. Remove the rule and confirm the denial.

   ```bash
   sudo rm /etc/sudoers.d/90-labuser; sudo -u labuser sudo -n /usr/bin/id
   ```

5. Read the log entry for one attempt.

   ```bash
   sudo journalctl -t sudo -n 5 2>/dev/null || sudo grep sudo /var/log/auth.log | tail -3
   ```

## Common mistakes

### `sudo: no valid sudoers sources found`

Cause: the main file or an include is malformed, often from a hand edit.

Fix: boot to a root shell or single-user mode, fix with `visudo`, and never edit `/etc/sudoers` directly.

### `sudoers file is world-writable` or `bad permissions`

Cause: a drop-in file with mode 644 or 666.

Fix: `chmod 440` on the file.

### A rule with a path does not match

Cause: the command was invoked with arguments or a different path, or the rule omitted arguments that must match.

Fix: use the absolute path from `command -v`, and understand that a rule without arguments permits any arguments.

### `NOPASSWD` spreads through a group rule

Cause: one broad rule grants everything without a password; narrow rules do not remove it.

Fix: check `sudo -l` for the whole picture, and remove broad group membership.

## Security notes

- A rule ending in `ALL` with `NOPASSWD` is equivalent to root for that user; treat such rules as findings.
- Wildcards in command paths (`/usr/bin/vi*`) allow argument injection; version-specific editors can spawn shells.
- `sudo` caches credentials; `timestamp_timeout=0` forces a password each time for high-risk hosts.
- Sudo logs the command but not its arguments in every configuration; enable `log_input` and `log_output` where audit requires it.
- Membership of `sudo` (Debian) or `wheel` (RHEL) is the usual root path; audit it first.

## Who uses this

- System administrators: delegating narrowly and auditing broadly.
- DevOps engineers: CI runners get scoped sudo rules, not `ALL`.
- Network engineers: appliances often lack sudo; the concept maps to privilege levels.
- Security practitioners: sudoers review is a standard privilege audit.
- Support staff: a scoped sudo rule is how they restart one service safely.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| Admin group | `sudo` | `wheel` |
| Default config | `/etc/sudoers` with `#includedir /etc/sudoers.d` | same |
| Log location | `/var/log/auth.log` | `/var/log/secure` |
| Group line for wheel | often commented | `%wheel ALL=(ALL) ALL` |

## Exercises

**Beginner.** Run `sudo -l` and list every command you may run.

**Intermediate.** Write a rule that allows one user to restart one service and nothing else, validate it, and test both an allowed and a denied command.

**Challenge.** An auditor finds `%sudo ALL=(ALL:ALL) ALL` and asks what it grants. Write the answer, the risk, and a narrower alternative for a support team of four.

## Knowledge check

1. Which file and directory does sudo read?
2. Which rule wins when several match?
3. Why must drop-in files be mode 440?
4. What does `sudo -n` do?
5. Why is `NOPASSWD: ALL` equivalent to root?

## Summary and further reading

Sudo authenticates the user, applies the last matching rule, runs the command as the target and logs it. Keep drop-ins narrow, validate with `visudo -c`, and audit `sudo -l` for everyone with access.

- `man 5 sudoers`, `man 8 visudo`, `man 8 sudo`
- sudo project documentation: <https://www.sudo.ws/docs/>

## Navigation

Previous: [passwd, chage and password ageing](07-passwd-chage-and-password-ageing.md)
Next: [su and switching identities](09-su-and-switching-identities.md)
Module: [Module 04 overview](README.md)
