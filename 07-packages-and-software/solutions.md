# Module 07 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `dpkg-query -W | wc -l` or `rpm -qa | wc -l`.

**2.** `apt-cache policy <pkg>` or `dnf info <pkg>`.

**3.** `dpkg -L <pkg> | head -3`, then `dpkg -S /path`; on RHEL `rpm -ql`, `rpm -qf` and `rpm -qf`.

**4.** `update` refreshes indexes only; `upgrade` installs newer versions.

**5.** Removed, with configuration files remaining.

## Intermediate

**6.** `apt-mark hold`, `apt-mark showhold`, `apt-mark unhold`.

**7.** `rpm -V pkg` silent and exit 0 is intact; `debsums -c pkg` on Debian. A `5` difference means the digest changed.

**8.** `make install DESTDIR=/tmp/stage` then `find /tmp/stage -type f`.

**9.** `dpkg-deb --build stage out.deb` or `rpmbuild -bb spec`; ownership via `dpkg -S` or `rpm -qf`.

**10.** `needrestart -b` or `dnf needs-restarting -r`; exit 1 means reboot required.

## Challenge

**11.** deb822 entry with `Signed-By` to a key in `/etc/apt/keyrings/`, and a `Pin-Priority` of 100 so the distribution wins. Key scoped, repository not authoritative, removal is deleting two files.

**12.** The source build shadows the packaged library, so security updates never reach it and dependency resolution lies. Detect with `ldd` on binaries and `ls -l /usr/local/lib`. Resolve by packaging your build into an internal repository, or by removing it and using the distribution version.

**13.** Test ring first, then two pilot hosts, then the rest; `dnf history undo` or a snapshot as rollback; `needrestart`/`needs-restarting` after; record versions before and after in the ticket.

**14.** `ls /etc/apt/sources.list.d/`, `grep -h URIs`, `ls /etc/yum.repos.d/`, `rpm -q gpg-pubkey`, plus the approval record.

## Quiz answers

1. Payload, metadata, dependencies and scripts.
2. Installed packages, their files and their states.
3. Two packages requiring incompatible versions of the same dependency.
4. Two sources can own the same file and overwrite each other.
5. Removed, configuration remains.
6. Indexes only.
7. It never removes a package to satisfy a dependency.
8. `apt install ./file.deb` or `apt --fix-broken install`.
9. `/etc/apt/keyrings/` with `Signed-By`.
10. `rpm -qf`.
11. Silent output and exit 0.
12. The recorded file digest differs.
13. The transaction.
14. It resolves dependencies and records history.
15. The catalogue signed by that key.
16. Which repository may use the key.
17. So security updates can be disabled independently.
18. `Enabled: no` or `enabled=0`.
19. It can sign any repository.
20. Read it, verify its hash, then run it.
