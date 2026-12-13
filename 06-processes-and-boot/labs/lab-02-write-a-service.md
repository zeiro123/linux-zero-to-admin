# Lab 02: Write and harden a service

| | |
|---|---|
| Module | 06 |
| Time | 35 minutes |
| Environment | VM or privileged systemd container |

## Goal

Write a unit that runs a small script, survives a crash, logs to the journal and runs without root.

## Scenario

A monitoring script must run continuously, restart if it dies, and be unable to write outside its own directory. Security has asked for the hardening settings that cost nothing.

## Setup

```bash
sudo useradd --system --no-create-home --shell /usr/sbin/nologin mon 2>/dev/null
sudo mkdir -p /var/lib/mon
sudo tee /usr/local/bin/mon.sh >/dev/null <<'EOF'
#!/bin/sh
while :; do echo "check at $(date -Iseconds)"; sleep 10; done
EOF
sudo chmod 755 /usr/local/bin/mon.sh
sudo chown mon:mon /var/lib/mon
```

## Tasks

1. Write `mon.service` with `User=mon`, `Restart=on-failure` and `RestartSec=5`.
2. Add `NoNewPrivileges=yes`, `ProtectSystem=strict`, `ProtectHome=yes`, `PrivateTmp=yes` and `ReadWritePaths=/var/lib/mon`.
3. Validate, start, and confirm the user it runs as.
4. Kill it and prove systemd restarted it.
5. Run `systemd-analyze security mon` and note the score.

## Hints

<details>
<summary>Hint 1</summary>

`systemd-analyze verify` catches unknown directives before you start.

</details>

<details>
<summary>Hint 2</summary>

`systemctl show mon -p User -p Restart -p MainPID`.

</details>

<details>
<summary>Hint 3</summary>

`systemctl kill -s KILL mon` then `journalctl -u mon -n 5`.

</details>

## Verification

```bash
systemctl is-active mon
systemctl show mon -p User -p Restart
ps -o user,pid,cmd -p "$(systemctl show -p MainPID --value mon)"
sudo systemctl kill -s KILL mon; sleep 6; systemctl is-active mon
journalctl -u mon -n 5 --no-pager
```

Expected: active, `User=mon`, the process owned by `mon`, active again after the kill, and journal lines showing the restart.

## Solution

```ini
[Unit]
Description=Monitoring loop
After=network.target

[Service]
User=mon
Group=mon
ExecStart=/usr/local/bin/mon.sh
Restart=on-failure
RestartSec=5
NoNewPrivileges=yes
ProtectSystem=strict
ProtectHome=yes
PrivateTmp=yes
ReadWritePaths=/var/lib/mon

[Install]
WantedBy=multi-user.target
```

## Cleanup

```bash
sudo systemctl disable --now mon; sudo rm -f /etc/systemd/system/mon.service /usr/local/bin/mon.sh
```
