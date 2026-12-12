# Module 05 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. State what r, w and x mean on a file and on a directory.
2. Convert `rw-r-----`, `rwxr-x---` and `r--r--r--` to octal.
3. Set a file to 640 and prove the mode with `stat`.
4. Show that umask 027 produces 640 files and 750 directories.
5. Show the difference between `u+x` and `a+x` on a file owned by you.

## Intermediate

6. Demonstrate that a user can list a directory they cannot traverse.
7. Build a shared directory where new files inherit the group, and prove it.
8. Show that a writable directory without sticky lets one user delete another's file.
9. Grant one user access with an ACL, show the `+` and the mask, then remove it.
10. Give a binary a capability instead of SUID and prove both facts.

## Challenge

11. A directory must be writable by a group, readable by nobody else, and safe from members deleting each other's files. State the mode, the special bits and why each is needed.
12. `chmod -R 644` was run on a web root. Describe the damage, the repair commands, and how you would prevent a repeat.
13. An auditor asks for every SUID binary and every file capability, with a justification for each. Write the commands and the format of the answer.
14. A backup restore leaves files owned by numeric UIDs. Explain the cause, the verification, and the two ways to fix it, with the risk of each.
