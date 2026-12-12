# Module 02 solutions

Worked answers, in the order of `exercises.md`.

## Beginner

**1.** `ls -F /` shows `bin@ boot/ dev/ …`. Links on the lab system: `bin`, `lib`, `lib64`, `sbin` into `/usr`, plus distribution-specific entries.

**2.** Absolute: `cd /home/<user>`. Relative from `/`: `cd var/log`, then `cd ../../home/<user>`.

**3.** Example `-rw-r----- 2 student student 29 Dec 12 20:21 report.txt`: regular file; owner read/write; group read; others none; link count 2; owner and group `student`; 29 bytes; modification time; name.

**4.** `mkdir -p ~/lab/x/{a,b}` then `touch ~/lab/x/{a,b}/f`.

**5.** `touch -t 202601010900 file && stat -c '%y' file` gives `2026-01-01 09:00:00`.

**6.** `cp` gives the file the current time and the umask-derived mode; `cp -p` keeps mode and timestamps, as shown by `stat -c '%n %a %y'` on both.

**7.** `stat -c '%i %h %n' a b` shows the same inode and a link count of 2 for both names.

**8.** `stat -c '%i %h %F %n' link target` shows different inode numbers and type `symbolic link` for the link, whose size is the length of the stored path.

## Intermediate

**9.** `find /usr/share/doc -name '*.gz' | wc -l`. The count is large because compressed changelogs and documentation are shipped per package; each package contributes several.

**10.** `find ~ -type f -size +5M -mtime -7 -printf '%s %p\n'`.

**11.** For example `ls /etc/[rs]*.conf` or `printf '%s\n' /etc/ssh/*.conf`; prove with `printf ... | wc -l`.

**12.** `mkdir -p ~/lab/deep/$(printf 'd/%.0s' {1..20})`, inspect with `find ~/lab/deep -type d | wc -l`, remove with `rm -ri ~/lab/deep` after listing it. Deep paths can exceed `PATH_MAX` on some operations; `find -delete` handles them better than globs.

**13.** Delete one name, then `stat -c '%h'` on the survivor shows 1. After both names are gone, `lsof +L1` shows a process holding the file, which keeps the blocks allocated.

**14.** `df` includes space held by deleted-open files and reserved blocks; `du` only counts what it can walk. Test: `df -h /tmp`, `du -sh /tmp`, then create and delete a large file held open by a process and compare again.

## Challenge

**15.** Diagnosis: `df -i`, then `find /var -xdev -type f | wc -l` per candidate directory, then `du` for space. Cleanup: identify the directory with the most files, confirm with the application owner, delete in batches, and check `lsof` for open files. If the workload genuinely needs millions of small files, plan a filesystem with a different inode ratio.

**16.** `releases/2026-12-12/`, `current -> releases/2026-12-12`. Deploy: `rsync -a build/ releases/2026-12-12/`, then `ln -sfn releases/2026-12-12 current`. Rollback: `ln -sfn releases/2026-12-11 current`. Failure mode: a process with `current` open keeps the old target; and `ln -sfn` into a symlink without `-n` can create a link inside the target directory.

**17.** `find / -xdev -type f -perm -0002 ! -path '/tmp/*' ! -path '/proc/*' -print`. `-xdev` prevents following into other filesystems, the two exclusions remove the intentionally world-writable areas, and `-type f` avoids directories.

**18.** Unquoted `$DIR` splits on spaces; an empty `$DIR` becomes `rm -rf /*`; a glob in `$DIR` expands; a leading dash in a filename becomes an option. Safer: `rm -rf -- "${DIR:?}"` with a guard that the variable is set, a check that it is an absolute path under an expected root, and no glob.

## Quiz answers

1. One tree with defined meanings for each top-level directory.
2. `/etc` holds host-specific configuration; `/usr` is reproducible and shareable.
3. `/bin`, `/sbin` and `/lib` are symlinks into `/usr` directories.
4. `/var/lib/<app>`, because `/usr` may be read-only and is not backed up as state.
5. Recovered fragments after a filesystem check on ext4.
6. Absolute begins with `/`; relative is resolved against the working directory.
7. `.` is the directory itself, `..` its parent.
8. The kernel resolves it; `cd` must change the shell's own state.
9. When a symlink is in the path; `pwd -P` resolves it.
10. Type and permissions, link count, owner, group, size, timestamp, name.
11. A second name for the same inode; the data survives until the count is zero.
12. Link count 2 plus the number of subdirectories.
13. `*` means any characters; `?` exactly one; a glob is not a regular expression.
14. When the glob matches nothing and the shell passes the literal pattern.
15. Brace expansion runs before globbing and does not check existence.
16. A second name for an existing inode, created with `ln` without `-s`.
17. It cannot cross filesystems, and directory hard links are restricted.
18. A small file whose content is a path, resolved at lookup time; its size is the length of that path.
19. Relative links survive moving the containing tree; absolute links do not.
20. A symlink in a world-writable directory redirecting a privileged write; mitigated by `fs.protected_symlinks` and safe temporary-file handling.
