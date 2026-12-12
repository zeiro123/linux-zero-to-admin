# Module 02 exercises

Three tiers. Attempt each before reading `solutions.md`. Destructive steps are marked.

## Beginner

1. List the root with type markers and name every symbolic link you see.
2. From `/`, reach your home directory with an absolute path, then reach `/var/log` with a relative path from `/`.
3. Explain every field of one line of `ls -l` output.
4. Create `~/lab/x/{a,b}` and a file in each, using one command.
5. Change a file's timestamp to 1 January 2026 and prove it with `stat`.
6. Show the difference between `cp -p` and `cp` for the same file.
7. Prove that two names are hard links to one inode.
8. Prove that a symbolic link has a different inode from its target.

## Intermediate

9. Find every file in `/usr/share/doc` whose name ends in `.gz`, count them, and explain why the count is large.
10. Find files larger than 5 MB modified in the last seven days under your home directory.
11. Write a pattern that matches exactly the `.conf` files in `/etc` you choose, and prove the match count.
12. Create a directory tree 20 levels deep and show it with `find`, then remove it safely. (Destructive)
13. Show that deleting one of two hard links does not free the data, and demonstrate what would keep the space after both are deleted.
14. Explain why `du -sh` of a directory and `df` of its filesystem can disagree, with a concrete test.

## Challenge

15. A filesystem reports 100 percent inode use with free blocks. Write the diagnosis and the cleanup plan, including how to find the offending directory and how to avoid deleting open files.
16. Design a release layout using `current` as a symbolic link, and write the commands to deploy, switch and roll back. State one failure mode of the switch.
17. Write a `find` expression that reports world-writable files outside `/tmp` and `/proc`, without crossing filesystems, and explain each exclusion.
18. A colleague proposes `rm -rf $DIR/*` in a nightly job. List four ways it can destroy the wrong data and give the safer form for each.
