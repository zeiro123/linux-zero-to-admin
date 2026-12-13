# Lab 04: Recover a failed service

| | |
|---|---|
| Module | 06 |
| Time | 30 minutes |
| Environment | VM or privileged systemd container |

## Goal

Diagnose three deliberately broken units from the journal alone, then fix each.

## Setup

```bash
sudo tee /etc/systemd/system/bad1.service >/dev/null <<'EOF'
[Service]
ExecStart=/usr/local/bin/does-not-exist
EOF
sudo tee /etc/systemd/system/bad2.service >/dev/null <<'EOF'
[Service]
Type=oneshot
ExecStart=/bin/false
EOF
sudo tee /etc/systemd/system/bad3.service >/dev/null <<'EOF'
[Service]
ExecStart=/bin/sh -c 'exit 1'
Restart=on-failure
RestartSec=1
EOF
sudo systemctl daemon-reload
```

## Tasks

1. Start each unit and record the failure.
2. Read `status` and the journal for each, and name the distinct cause.
3. Fix `bad1` by creating the missing executable.
4. Fix `bad2` so it succeeds, without changing `Type=`.
5. Explain why `bad3` keeps restarting and how you would stop it.

## Hints

<details>
<summary>Hint 1</summary>

`status=203/EXEC` means the executable could not be executed.

</details>

<details>
<summary>Hint 2</summary>

A oneshot that exits non-zero is `failed`, not `active`.

</details>

<details>
<summary>Hint 3</summary>

`systemctl stop bad3` ends the restart loop.

</details>

## Verification

```bash
for u in bad1 bad2; do systemctl status $u --no-pager | head -4; done
systemctl is-active bad3
journalctl -u bad3 -n 4 --no-pager
```

Expected: `bad1` and `bad2` become active after the fixes; `bad3` is active or in auto-restart until stopped, with repeated start lines in the journal.

## Solution

- `bad1`: `203/EXEC`, the binary is absent. Fix: `printf '#!/bin/sh\nexit 0\n' | sudo tee /usr/local/bin/does-not-exist >/dev/null; sudo chmod 755 /usr/local/bin/does-not-exist`.
- `bad2`: exit status 1 makes a oneshot `failed`. Fix: change `ExecStart` to something that succeeds, such as `/bin/true`.
- `bad3`: `Restart=on-failure` restarts it every second forever; `systemctl stop bad3` is the correct stop, and the loop is visible as repeated `Starting` lines in the journal.

## Cleanup

```bash
sudo systemctl disable --now bad1 bad2 bad3 2>/dev/null
sudo rm -f /etc/systemd/system/bad1.service /etc/systemd/system/bad2.service /etc/systemd/system/bad3.service /usr/local/bin/does-not-exist
sudo systemctl daemon-reload
```
