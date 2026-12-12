# Module 01 exercises

Three tiers. Attempt each before reading `solutions.md`. Nothing here changes a system permanently except where stated.

## Beginner

1. List the five jobs of an operating system and name the Linux component responsible for each.
2. Print your distribution, kernel release and architecture in three separate commands, and say which line of output belongs to which question.
3. Find the package that owns `/usr/bin/ls` and the package that owns `/usr/bin/awk`.
4. State whether your system is on a fixed or rolling release, and where you found that out.
5. Read the licence of one installed package and classify it as permissive or copyleft.
6. Run `tty` in a terminal and in a pipeline, and explain the difference in one sentence.
7. Name the shell your login uses, the shell a script with `#!/bin/sh` uses, and the file that decides the second.

## Intermediate

8. Compare the manual page for `ls` on your system with `man -w ls`. What does the path tell you?
9. Show, with two commands, that a value containing a space becomes two arguments when unquoted.
10. Reproduce the difference between `LC_ALL=C` and `LC_ALL=C.UTF-8` using `locale charmap`, and explain what a program would do differently.
11. Set a prompt that shows user, host and full path, then demonstrate that it updates after `cd`.
12. Find, using only `apropos`, a command that reports free disk space, and name the section of its manual page.
13. Build a history configuration that appends across sessions and ignores duplicates, then prove the duplication is gone.

## Challenge

14. A colleague's script fails with `[[: not found` when run by cron but works in their terminal. Explain the cause, and give two fixes with the trade-off of each.
15. A CSV import breaks on one server and works on another. Write an investigation plan of no more than six commands that would isolate locale, encoding and time zone as causes.
16. A vendor's instructions say "upgrade your kernel to 6.12 or later". Your distribution ships 5.14 with backported fixes. Write the reply you would send, covering support, packaging and rollback.
