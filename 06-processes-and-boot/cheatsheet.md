# Module 06 cheat sheet

One page for revision. Every command here is taught in module 06.

## Boot

```bash
[ -d /sys/firmware/efi ] && echo UEFI || echo legacy
cat /proc/cmdline                 tr ' ' '\n' < /proc/cmdline
uname -r                          systemd-analyze
systemd-analyze blame | head -5   systemd-analyze critical-chain
sudo update-grub                  # Debian
sudo grub2-mkconfig -o /boot/grub2/grub.cfg   # RHEL
sudo update-initramfs -u -k all   # Debian
sudo dracut --force               # RHEL
```

Recovery on your own VM only: edit the kernel line at the GRUB menu, append `rw init=/bin/bash`, boot, `passwd`, then `exec /sbin/init`.

## systemd

```bash
systemctl is-system-running       systemctl --failed
systemctl list-units --type=service
systemctl list-units --type=target
systemctl list-dependencies multi-user.target
systemctl cat UNIT                systemctl show UNIT -p Restart
systemctl status UNIT             systemctl daemon-reload
systemctl enable --now UNIT       systemctl disable --now UNIT
systemctl mask UNIT               systemctl get-default
sudo systemctl set-default multi-user.target
systemd-analyze verify /etc/systemd/system/x.service
systemd-analyze security UNIT
systemd-analyze calendar '*:0/15'
```

## Units

```ini
[Unit]
Description=        After=            Wants=            Requires=

[Service]
Type=simple|oneshot|forking|notify
ExecStart=          User=             Group=            WorkingDirectory=
Restart=on-failure  RestartSec=5      EnvironmentFile=
NoNewPrivileges=yes ProtectSystem=strict  ProtectHome=yes  PrivateTmp=yes
ReadWritePaths=     CPUQuota=20%

[Install]
WantedBy=multi-user.target
```

## Processes

```bash
ps aux            ps -ef --forest      ps -eo pid,ppid,stat,%cpu,%mem,cmd --sort=-%cpu
ps -o pid,stat,ni,cmd -p PID
top -b -n1        top -p PID           nproc; cat /proc/loadavg
pgrep -a NAME     pkill -x NAME        kill -l
kill -TERM PID    kill -9 PID          kill -0 PID
jobs -l           bg %1   fg %1        disown %1
nohup cmd > f 2>&1 &    setsid cmd < /dev/null > f 2>&1 &
nice -n 10 cmd    renice -n 15 -p PID
```

## Logs

```bash
journalctl -u UNIT -f             journalctl -u UNIT -p err -b
journalctl --since '10 min ago'   journalctl -b -1 -p err
journalctl --list-boots           journalctl --vacuum-time=7d
journalctl -o json-pretty
logrotate -d /etc/logrotate.d/app    # dry run
logrotate -f /etc/logrotate.d/app    # force
```
