# Lab 01: Onboard a user properly

| | |
|---|---|
| Module | 04 |
| Time | 30 minutes |
| Environment | Disposable virtual machine or container with root |

## Goal

Create an account that satisfies a written onboarding request, and prove each requirement.

## Scenario

The request reads: "Alice Anderson joins the dev team on Monday. She needs a home directory, bash, membership of the dev group, a 90-day password policy, and no sudo. Her UID must be 2101 so file ownership matches the build server."

## Setup

```bash
sudo groupadd -g 2100 dev
```

Expected result: `getent group dev` prints `dev:x:2100:`.

## Tasks

1. Create the account with the requested UID, group, shell and comment.
2. Set a temporary password and force a change at first login.
3. Apply a 90-day maximum with seven days of warning.
4. Prove the account is not in any administrative group.
5. Record the evidence: one command per requirement, with its output.

## Hints

<details>
<summary>Hint 1</summary>

`useradd -m -u 2101 -g dev -s /bin/bash -c "Alice Anderson" alice`

</details>

<details>
<summary>Hint 2</summary>

`echo 'alice:TempPassw0rd!' | sudo chpasswd` then `sudo chage -d 0 alice`.

</details>

<details>
<summary>Hint 3</summary>

`id alice` shows every group; `sudo -l -U alice` shows sudo rights, which should say the user is not allowed to run sudo.

</details>

## Verification

```bash
getent passwd alice
id alice
sudo chage -l alice | head -2
sudo -l -U alice
ls -ld /home/alice
```

Expected: UID 2101, primary group dev, groups without sudo or wheel, expiry around 90 days, no sudo rights, home owned by alice.

## Solution

```bash
sudo groupadd -g 2100 dev
sudo useradd -m -u 2101 -g dev -s /bin/bash -c "Alice Anderson" alice
echo 'alice:TempPassw0rd!' | sudo chpasswd
sudo chage -d 0 -M 90 -W 7 alice
sudo passwd -S alice
```

Evidence table: record command, output and the requirement it proves. A reviewer should be able to reconstruct the account from that table alone.

## Cleanup

```bash
sudo userdel -r alice
sudo groupdel dev
id alice 2>&1 | head -1
```
