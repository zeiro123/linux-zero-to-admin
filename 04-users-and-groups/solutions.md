# Module 04 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** A UID is the number the kernel uses; the name is a lookup in the name service. Both appear in `/etc/passwd`, but access decisions use the number.

**2.** Example: `alice:x:2001:2000:Alice Anderson:/home/alice:/bin/bash` with fields name, password placeholder, UID, GID, comment, home, shell.

**3.** `/etc/passwd` must be readable so programs and users can look up names; the hash moved to `/etc/shadow` so that readability does not expose credentials.

**4.** `chage -l "$(id -un)"`: the `Password expires` line gives the date, `never` if the maximum is 99999.

**5.** `id -g` prints the primary GID; `id -G` lists all groups including supplementary ones.

## Intermediate

**6.** `groupadd auditors; gpasswd -a alice auditors; id alice; gpasswd -d alice auditors; getent group auditors`.

**7.** `-G` replaces the supplementary list with exactly the groups given; `-aG` appends, keeping existing ones.

**8.** `passwd -l alice` prefixes the hash with `!`; `passwd -S alice` shows `L`; `passwd -u alice` restores it.

**9.** Rule in `/etc/sudoers.d/90-name`, mode 440, `visudo -c`; test with `sudo -u user sudo -n <cmd>` for allowed and denied.

**10.** `su - alice -c 'pwd'` prints the target's home; `su alice -c 'pwd'` prints the caller's working directory.

**11.** `pam_unix` checks the password; on success the stack skips one module, bypassing `pam_deny`; on failure `pam_deny` stops it.

## Challenge

**12.** UID 0 means full privilege, a shell means it can be reached, and no password means anyone who can reach the console or a service can use it. Check what processes run as it, what files it owns, and whether it is needed at all before locking it.

**13.** Account disable (`chage -E 0`), password lock, sudo rule removal, SSH key removal from every `authorized_keys`, cron and systemd timer removal, database grants, API tokens, file ownership reassigned by UID, and a record of each action with a timestamp.

**14.** Staff: 90-day maximum, 7-day warning. Contractors: expiry date on the account, 30-day maximum. Service accounts: no interactive shell, key-only access, "never" justified by a compensating control such as key rotation and network restriction.

**15.** The five commands from lesson 04.11 wrapped in a script that prints `date -I` and `hostname`; store the output because an audit compares two points in time and a single reading cannot show change.

## Quiz answers

1. Effective UID, effective GID and the supplementary group list.
2. Real UID is who started the process; effective UID is what it may use.
3. They cannot be logged into, so a compromised service cannot become a shell.
4. The name service switch, which may include directory services.
5. Any UID 0 account is root, so a second one is an unmonitored root path.
6. Name, password placeholder, UID, GID, comment, home, shell.
7. So programs can map numeric ownership to names.
8. The hash is in `/etc/shadow`.
9. Field 6.
10. It locks the file and checks syntax, avoiding a broken account database.
11. Nine; field 3 is days since 1 January 1970.
12. Because it can only be guessed, never reversed.
13. Locked password; no password possible.
14. `99999` means never expires.
15. It only affects password authentication, not keys or root's `su`.
16. Four: name, password placeholder, GID, members.
17. In `/etc/passwd` field 4.
18. `-G` replaces the list; `-aG` appends.
19. New files inherit the directory's group.
20. `sudo`, `wheel`, `docker` and `disk` are the usual root-equivalent groups.
