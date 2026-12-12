# Module 05 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** File: read contents, change contents, execute as a program. Directory: list names, create or delete entries, traverse to entries.

**2.** 640, 750, 444.

**3.** `chmod 640 f; stat -c '%a %A' f` prints `640 -rw-r-----`.

**4.** `(umask 027; touch f; mkdir d; stat -c '%a %n' f d)` gives 640 and 750.

**5.** `u+x` adds execute for the owner only; `a+x` adds it for owner, group and other, which is usually too wide.

## Intermediate

**6.** `chmod 744 dir` then as another user: `ls dir` succeeds, `cat dir/file` fails with Permission denied.

**7.** `chmod 2775 dir` with group ownership set; a new file inside shows the directory's group.

**8.** `chmod 777 shared` without sticky: a second user can `rm` the first user's file.

**9.** `setfacl -m u:bob:rw f`, `getfacl -p f` shows `user:bob:rw-` and `mask::rw-`, `ls -l` shows `+`; `setfacl -x u:bob f` removes it.

**10.** `setcap cap_net_raw+ep bin; getcap bin; ls -l bin` shows no `s` in the owner field.

## Challenge

**11.** `3770` with group `team`: SGID for group inheritance, sticky for deletion protection, `770` to exclude others.

**12.** Directories lost execute, so nothing can be traversed or listed; files became read-only for the group. Repair with `find root -type d -exec chmod 755 {} +` and `find root -type f -exec chmod 644 {} +`; prevent with `find ... -type d` and a note in the runbook.

**13.** `sudo find / -xdev -perm -4000 -type f` and `sudo getcap -r / 2>/dev/null`; the answer is a table of path, owner, capability or SUID, purpose, and an approver.

**14.** The backup stored numeric ownership without the accounts existing on the target. Verify with `ls -ln` and `find / -nouser`; fix by creating the accounts with matching UIDs, or by `chown` to an existing account. Creating accounts preserves ownership but adds identities; `chown` is simpler but can grant access intended for someone else.

## Quiz answers

1. Read, write, execute.
2. Write allows truncation without read.
3. The interpreter must read the script.
4. Mount options such as `noexec` and `nosuid`, and ACLs.
5. It grants write to everyone.
6. Read lists names; execute traverses.
7. Create, delete and rename entries.
8. Names visible, contents unreachable.
9. 4, 2, 1.
10. SUID.
11. Symbolic describes a change; numeric a state.
12. It applies file modes to directories.
13. Capital `X` adds execute only where it is already set or on directories.
14. It runs with the file owner's effective UID.
15. To write `/etc/shadow`.
16. Linux ignores SUID on scripts.
17. It makes the filesystem ignore SUID and SGID bits.
18. New entries inherit the directory's group.
19. It restricts deletion to the file owner, directory owner and root.
20. Named entries are capped by the mask.
