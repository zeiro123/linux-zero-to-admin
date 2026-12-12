# Lab 02: Delegate one task with sudo

| | |
|---|---|
| Module | 04 |
| Time | 30 minutes |
| Environment | Disposable virtual machine or container with root and sudo installed |

## Goal

Give a support user the ability to restart one service, and nothing else, then prove the boundary.

## Scenario

The support rota needs to restart nginx out of hours without being able to do anything else as root. The security team requires a rule that names the exact command and logs who used it.

## Setup

```bash
sudo apt-get install -y nginx sudo 2>/dev/null || sudo dnf install -y nginx sudo
sudo useradd -m -s /bin/bash support1
echo 'support1:LabPassw0rd!' | sudo chpasswd
```

Expected result: nginx and sudo installed, `support1` exists.

## Tasks

1. Write a drop-in rule allowing only `systemctl restart nginx`.
2. Validate the sudoers syntax.
3. Prove the allowed command works.
4. Prove that a second command is denied.
5. Show where the attempt was logged.

## Hints

<details>
<summary>Hint 1</summary>

`systemctl` lives in `/usr/bin` on most distributions; confirm with `command -v systemctl`.

</details>

<details>
<summary>Hint 2</summary>

`echo 'support1 ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx' | sudo tee /etc/sudoers.d/90-support1`

</details>

<details>
<summary>Hint 3</summary>

Then `sudo chmod 440 /etc/sudoers.d/90-support1` and `sudo visudo -c`.

</details>

## Verification

```bash
sudo -u support1 sudo -n -l
sudo -u support1 sudo -n /usr/bin/systemctl restart nginx; echo "allowed=$?"
sudo -u support1 sudo -n /usr/bin/id; echo "denied=$?"
```

Expected: the listing shows the narrow rule; the restart returns 0; the `id` attempt is refused.

## Solution

```bash
sudo sh -c "echo 'support1 ALL=(root) NOPASSWD: /usr/bin/systemctl restart nginx' > /etc/sudoers.d/90-support1"
sudo chmod 440 /etc/sudoers.d/90-support1
sudo visudo -c
sudo -u support1 sudo -n -l
```

Logging: `sudo journalctl -t sudo -n 5` or `sudo tail -5 /var/log/auth.log`. The entry names the user, the command and the result.

## Cleanup

```bash
sudo rm /etc/sudoers.d/90-support1
sudo userdel -r support1
```
