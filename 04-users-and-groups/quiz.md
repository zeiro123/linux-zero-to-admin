# Module 04 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: recall

1. Which identities does the kernel check when a process opens a file?
2. What is the difference between the real and effective UID?
3. Why do service accounts have nologin shells?
4. What does `getent` consult that `/etc/passwd` does not?
5. Why is a second UID 0 account dangerous?
6. What are the seven fields of `/etc/passwd`, in order?
7. Why is `/etc/passwd` world-readable?
8. Where is the password hash stored?
9. Which `/etc/passwd` field decides where a user's files live?
10. Why use `vipw` rather than an editor?

## Section 2: applied

11. How many fields does a shadow record have, and what does field 3 contain?
12. Why is a hash not encryption?
13. What do `!` and `*` mean in the shadow password field?
14. What does a maximum password age of 99999 mean?
15. Why does locking a password not disable an account?
16. How many fields does `/etc/group` have, and what are they?
17. Where is a user's primary group recorded?
18. What is the difference between `usermod -G` and `usermod -aG`?
19. What does SGID on a directory do?
20. Which groups are effectively root?
