# Lab 03: Audit the account database

| | |
|---|---|
| Module | 04 |
| Time | 30 minutes |
| Environment | Disposable virtual machine with root |

## Goal

Produce a dated account review that lists privileged, dormant and misconfigured accounts.

## Scenario

An auditor asks for evidence that only current staff can log in, and that no account has a trivial configuration. You have one hour.

## Setup

```bash
mkdir -p ~/lab/m04 && cd ~/lab/m04
sudo useradd -m -s /bin/bash dormant-audit
sudo useradd -M -s /usr/sbin/nologin svc-audit
```

Expected: two extra accounts, one with a shell and no recent login, one with nologin.

## Tasks

1. List every account with UID 0.
2. List accounts whose shadow password field is empty.
3. List duplicate UIDs and GIDs.
4. List accounts with real shells and no login in the last 90 days.
5. List members of the administrative group.
6. Save the report with the date, hostname and command names.

## Hints

<details>
<summary>Hint 1</summary>

`last` needs `wtmp`; if it is missing, use the journal and say so in the report.

</details>

<details>
<summary>Hint 2</summary>

`sudo awk -F: '$8 != "" {print $1, $8}' /etc/shadow` lists account expiry day numbers.

</details>

<details>
<summary>Hint 3</summary>

Duplicate GIDs: `awk -F: '{print $3}' /etc/group | sort | uniq -d`.

</details>

## Verification

```bash
sudo awk -F: '$3 == 0 {print $1}' /etc/passwd
sudo awk -F: '$2 == "" {print $1}' /etc/shadow
awk -F: '{print $3}' /etc/passwd | sort | uniq -d
getent group sudo 2>/dev/null || getent group wheel
```

Expected: root alone for UID 0; no empty passwords; no duplicate UIDs; the support accounts absent from the admin group.

## Solution

```bash
{ echo "account review $(date -I) $(hostname)"
  echo "== uid 0"; sudo awk -F: '$3 == 0 {print $1}' /etc/passwd
  echo "== empty password"; sudo awk -F: '$2 == "" {print $1}' /etc/shadow
  echo "== duplicate uids"; awk -F: '{print $3}' /etc/passwd | sort | uniq -d
  echo "== shelled accounts"; awk -F: '$7 !~ /nologin|false/ {print $1, $7}' /etc/passwd
  echo "== admin group"; getent group sudo 2>/dev/null || getent group wheel
  echo "== recent logins"; last -n 10 2>/dev/null || echo "no wtmp; use journal"
} | tee account-review.txt
```

`dormant-audit` appears in the shelled list with no login record: a finding to confirm with its owner, not to delete during the audit.

## Cleanup

```bash
sudo userdel -r dormant-audit
sudo userdel svc-audit
cd ~ && rm -rf ~/lab/m04
```
