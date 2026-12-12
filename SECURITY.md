# Security policy

## Reporting a problem in this repository

If a lesson contains a command that is dangerous as written, a script that could damage a system, or a security claim that is wrong, open an issue or contact the maintainer privately for anything sensitive.

Please include:

- the file and section
- what happens, and on which distribution
- the command output, as text

## What this repository will never ask you to do

- Run a command against a system you do not own or have written permission to test.
- Disable a security control on a production host to make a lab work.
- Paste a credential into a lesson, an issue or a chat.

## Offensive material

Security lessons include attacker techniques only in the context of the reader's own isolated lab. Every such lesson states that written authorisation is required, and includes how to detect and prevent the technique. Requests to extend the material towards unauthorised testing will be declined.

## Secrets in the repository

`scripts/check-secrets.sh` and a full-history scan run in CI on every push. If a secret is ever committed by mistake, it is treated as compromised: rotate it first, then remove it.
