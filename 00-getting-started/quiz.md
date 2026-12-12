# Module 00 quiz

Twenty questions. Answers and explanations in `solutions.md`, in the same order.

## Section 1: recall

1. What does a type 2 hypervisor depend on from the processor?
2. What is the difference between an image and a container?
3. Which command reports the technology a system is virtualised by?
4. Which file identifies a distribution portably, on both families?
5. What does `available` mean in the output of `free -h`?
6. What does LVM add between a partition and a filesystem?
7. Which two security controls are active by default on Rocky but not on Ubuntu Server?
8. What does `--rm` do on `docker run`?
9. What is the difference between a snapshot and a backup?
10. What is the blast radius of a lab machine?

## Section 2: applied

11. Which command verifies a file against a published digest file, and what are the two possible failure signals to check?
12. On which systems does `sha256sum -c` return a non-zero status on mismatch?
13. How do you make a machine reachable from your other lab machines but not from the physical network?
14. How do you enable systemd inside WSL, and what must happen for it to take effect?
15. How do you prove that a container has no init system?
16. Which command lists snapshots on a VirtualBox machine?
17. Which environment variable or file makes WSL use metadata on Windows files?
18. Why does `ssh` refuse a private key with mode 644?

## Section 3: diagnostic

19. A container reports `systemd-detect-virt` as `wsl` rather than `docker`. Is the tool wrong? Explain what it is reporting.
20. An installer image fails its checksum twice from the same mirror but passes from another. What do you do next, and what do you record?
