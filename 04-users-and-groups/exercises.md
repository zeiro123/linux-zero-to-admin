# Module 04 exercises

Three tiers. Attempt each before reading `solutions.md`. Some steps change accounts; use a disposable machine.

## Beginner

1. State the difference between a UID and a user name, and where each is stored.
2. Write out your own `/etc/passwd` record with each of the seven fields labelled.
3. Explain why `/etc/passwd` is world-readable while `/etc/shadow` is not.
4. Read your account's ageing with `chage -l` and say when the password expires.
5. Show the difference between your primary and supplementary groups.

## Intermediate

6. Create a group and a user, add the user as a supplementary member, prove it, then remove it.
7. Show what `usermod -G` does compared with `usermod -aG` on a user with two groups.
8. Lock a throwaway account's password, show the marker, then unlock it.
9. Write a sudo rule for one command, validate it, and prove that a second command is denied.
10. Explain what `su -` changes compared with `su`, with output from both.
11. Read a PAM `auth` stack and explain the jump logic in `[success=1 default=ignore]`.

## Challenge

12. An account has UID 0, a shell and no password. Explain why that is the worst combination on the system, and what you would check before changing it.
13. A departing administrator has sudo, SSH keys, cron jobs and database grants. Write the offboarding checklist with evidence for each item.
14. Design password and account policy for staff, contractors and service accounts, with one compensating control for each "never expires".
15. Write a single script that produces the five account-audit checks with a timestamp, and explain why the output must be stored rather than read once.
