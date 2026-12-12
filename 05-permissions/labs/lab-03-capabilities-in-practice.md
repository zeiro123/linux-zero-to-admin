# Lab 03: Grant one privilege with capabilities

| | |
|---|---|
| Module | 05 |
| Time | 25 minutes |
| Environment | VM or container with `libcap2-bin` installed |

## Goal

Let a non-root program perform one privileged action using a file capability, and audit the result.

## Scenario

A small service must send ICMP packets, which normally needs root or SUID. Security has refused SUID. You must grant only the raw-socket capability.

## Setup

```bash
sudo apt-get install -y libcap2-bin 2>/dev/null || sudo dnf install -y libcap
cp /bin/true /tmp/cap-target
```

## Tasks

1. Give the copy `cap_net_raw` and read it back.
2. Confirm the file is not SUID.
3. Run it as a normal user and confirm it executes.
4. Audit all capabilities on the system.
5. Remove the capability and confirm the audit is clean.

## Hints

<details>
<summary>Hint 1</summary>

`sudo setcap cap_net_raw+ep /tmp/cap-target`

</details>

<details>
<summary>Hint 2</summary>

`getcap /tmp/cap-target` and `ls -l /tmp/cap-target` show the grant and the absence of SUID.

</details>

<details>
<summary>Hint 3</summary>

`sudo getcap -r / 2>/dev/null` audits; `setcap -r` removes.

</details>

## Verification

```bash
getcap /tmp/cap-target
ls -l /tmp/cap-target
sudo -u nobody /tmp/cap-target; echo "ran=$?"
sudo getcap -r / 2>/dev/null | grep cap-target || echo "none"
```

Expected: the capability listed, mode `-rwxr-xr-x+`, exit 0, then no entry after removal.

## Solution

```bash
sudo setcap cap_net_raw+ep /tmp/cap-target
getcap /tmp/cap-target
ls -l /tmp/cap-target
sudo -u nobody /tmp/cap-target
sudo setcap -r /tmp/cap-target
sudo getcap -r / 2>/dev/null | grep cap-target || echo "none"
```

The capability is narrower than SUID because the process gains raw-socket access only, not root's file access or process control.

## Cleanup

```bash
sudo rm -f /tmp/cap-target
```
