# Lab 03: Schedule a script with a systemd timer

| | |
|---|---|
| Module | 11 |
| Time | 30 minutes |
| Environment | VM or privileged systemd container |

## Goal

Run a script on a schedule with logging, catch-up and no overlap.

## Tasks

1. Write a script that appends a timestamped line to a log.
2. Create a `Type=oneshot` service for it.
3. Create a timer that runs every two minutes with `Persistent=true`.
4. Validate the calendar expression before enabling anything.
5. Enable and confirm the next run time.
6. Trigger a run manually and read the journal.
7. Explain what happens to a missed run during downtime.

## Hints

<details>
<summary>Hint 1</summary>

`systemd-analyze calendar '*:0/2'` prints the normalised form and next elapse.

</details>

<details>
<summary>Hint 2</summary>

`systemctl list-timers UNIT` shows `NEXT` and `LEFT`.

</details>

<details>
<summary>Hint 3</summary>

`systemctl start UNIT.service` runs it now without touching the schedule.

</details>

## Verification

```bash
systemctl list-timers stamp.timer --no-pager
sudo systemctl start stamp.service
journalctl -u stamp -n 3 --no-pager
tail -2 /var/log/stamp.log
```

Expected: a next run time, journal entries showing success, and two appended lines after two manual runs.

## Solution

```bash
sudo tee /usr/local/bin/stamp.sh >/dev/null <<'EOF'
#!/bin/bash
set -euo pipefail
printf '%s run\n' "$(date -Iseconds)" >> /var/log/stamp.log
EOF
sudo chmod 755 /usr/local/bin/stamp.sh

sudo tee /etc/systemd/system/stamp.service >/dev/null <<'EOF'
[Service]
Type=oneshot
ExecStart=/usr/local/bin/stamp.sh
EOF
sudo tee /etc/systemd/system/stamp.timer >/dev/null <<'EOF'
[Timer]
OnCalendar=*:0/2
Persistent=true
[Install]
WantedBy=timers.target
EOF
sudo systemctl daemon-reload
systemd-analyze calendar '*:0/2' | head -3
sudo systemctl enable --now stamp.timer
systemctl list-timers stamp.timer --no-pager
```

With `Persistent=true`, a run missed because the machine was off happens once at the next boot; without it, the miss is simply skipped.

## Cleanup

```bash
sudo systemctl disable --now stamp.timer; sudo rm -f /etc/systemd/system/stamp.{service,timer} /usr/local/bin/stamp.sh /var/log/stamp.log; sudo systemctl daemon-reload
```
