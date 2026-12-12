# Module 02 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: recall

1. What problem does the Filesystem Hierarchy Standard solve?
2. Why is `/etc` host-specific while `/usr` is shareable?
3. What is the `/usr` merge?
4. Where should an application keep its state, and why not in `/usr`?
5. What does `/lost+found` contain?
6. What makes a path absolute?
7. What do `.` and `..` mean?
8. Why must `cd` be a shell builtin?
9. When do `pwd` and `pwd -P` differ?
10. What are the six fields of a long listing before the filename?

## Section 2: applied

11. What is a hard link, in terms of inodes and names?
12. What is the link count of a directory, and why?
13. What is the difference between `*` and `?` in a glob, and between a glob and a regular expression?
14. When does a glob pass the literal pattern to the command?
15. When does brace expansion happen, relative to globbing?
16. What does `ln` do without `-s`?
17. What are the two things a hard link cannot do?
18. What does a symbolic link store, and what is its size?

## Section 3: diagnostic

19. When is a relative symlink better than an absolute one?
20. What attack does `fs.protected_symlinks` mitigate?
