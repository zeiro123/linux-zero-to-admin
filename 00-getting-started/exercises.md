# Module 00 exercises

Three tiers. Attempt each before reading `solutions.md`. Everything here is safe to run in a lab; nothing needs a production system.

## Beginner

1. Prove, in three commands, which distribution and version you are running and what kernel it has.
2. Create a directory tree `lab/module00/{notes,scratch}` under your home directory and show it with `tree` or `find`.
3. Take a snapshot of your lab machine, make one change, restore, and show that the change is gone.
4. Run `free -h` and `df -h /` and write one sentence explaining which number tells you whether you can start another virtual machine.
5. Explain the difference between the private and public halves of an SSH key, and show the permissions of both files.

## Intermediate

6. Build the same five-part comparison between Ubuntu and Rocky: identity, package manager version, kernel release, installed package count, and firewall state. Present it as a table.
7. Run `sha256sum -c` against a file you deliberately changed, on both a GNU coreutils and a uutils coreutils system if you can. Record the exit status of each and explain what a script that tests only the exit status would conclude.
8. Start a container from `ubuntu:26.04`, show that it has no `systemctl`, and explain in two sentences why a service cannot be managed there.
9. Use `systemd-detect-virt` in a virtual machine, inside WSL, and inside a container. Record all three results and explain each.
10. Enable systemd in WSL, start `cron`, and prove that PID 1 is systemd.

## Challenge

11. Write a build note for your Ubuntu machine: eight to twelve numbered steps that would let a colleague rebuild it, including the checksum step and the snapshot step.
12. Design a lab for a module 08 exercise in which you will destroy and rebuild a filesystem. State the snapshot name, where the snapshot lives, and what you will do if the snapshot itself is unusable.
13. Draft a one-page "lab rules" document for a team of four juniors: networking, snapshots, cloud cost, and what they may never test against. Justify each rule in one sentence.
14. Simulate a failure: with a machine you can rebuild, delete its snapshot chain and try to restore. Record the exact error, then rebuild the machine and explain what you would have done differently.
