# Lab 01: Build a shared team directory

| | |
|---|---|
| Module | 05 |
| Time | 30 minutes |
| Environment | Disposable VM or container with two users in one group |

## Goal

Build a directory where a team can collaborate, where new files keep the team's group, and where members cannot delete each other's work.

## Scenario

Two developers need a shared workspace. Both are in the `team` group. They must be able to create and edit files, must not be able to delete each other's, and outsiders must have no access.

## Setup

```bash
sudo groupadd -f team
sudo useradd -m -G team dev1 2>/dev/null; sudo useradd -m -G team dev2 2>/dev/null
```

## Tasks

1. Create `/srv/team`, owned by root, group `team`.
2. Set the mode so the group can write and nobody else can enter.
3. Make new files inherit the group.
4. Prevent members deleting each other's files.
5. Prove all four properties with commands, as each user.

## Hints

<details>
<summary>Hint 1</summary>

`chmod 3770` combines SGID (2) and sticky (1) with `rwxrwx---`.

</details>

<details>
<summary>Hint 2</summary>

After changing group membership, users need a new session for it to apply.

</details>

<details>
<summary>Hint 3</summary>

Test deletion with one user removing a file created by the other; expect "Operation not permitted".

</details>

## Verification

```bash
ls -ld /srv/team
sudo -u dev1 touch /srv/team/one.txt
ls -l /srv/team/one.txt
sudo -u dev2 rm -f /srv/team/one.txt 2>&1 | head -2
sudo -u nobody ls /srv/team 2>&1 | head -2
```

Expected: mode `drwxrws--T` or `drwxrws--t`; the file's group is `team`; dev2's deletion is refused; nobody is denied.

## Solution

```bash
sudo mkdir -p /srv/team
sudo chown root:team /srv/team
sudo chmod 3770 /srv/team
```

SGID makes new files group `team`; sticky protects them from each other; `770` excludes everyone else. The `T` versus `t` in the listing depends on whether others have execute, which they do not here.

## Cleanup

```bash
sudo rm -rf /srv/team
```
