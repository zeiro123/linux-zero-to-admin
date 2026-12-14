# Module 10 exercises

Three tiers. Attempt each before reading `solutions.md`.

## Beginner

1. Name the three SSH protocol layers.
2. State which key is copied to a server and which never leaves your machine.
3. Show the fingerprint of a public key.
4. Explain what `known_hosts` records.
5. Give the command to copy one file to a remote host on port 2222.

## Intermediate

6. Write an `~/.ssh/config` block that makes `ssh db` connect as `ops` on port 2222 with a specific key and a keepalive.
7. Prove that a password login is refused after disabling password authentication.
8. Show that a second rsync run transfers almost nothing.
9. Reach a loopback-only service through a local forward and prove it with a status code.
10. List the effective `sshd` configuration values for three hardening settings.

## Challenge

11. A server must allow three named administrators, refuse passwords, refuse direct root login and permit only keys from a bastion. Write the configuration and the one command that proves it before a reload.
12. Design a backup that keeps seven daily snapshots with hard links, and state what happens to the space saving when one file changes every day.
13. An engineer wants `-R` forwarding so a vendor can reach an internal database. Explain the exposure and propose the safer design.
14. A long migration must survive disconnects and be observable without attaching. Write the tmux commands to run it and to check it.
