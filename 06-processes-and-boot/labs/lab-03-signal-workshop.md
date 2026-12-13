# Lab 03: Signal workshop

| | |
|---|---|
| Module | 06 |
| Time | 25 minutes |
| Environment | Any Linux shell |

## Goal

Send each important signal to a program that reports what it received, and observe the difference between catchable and uncatchable signals.

## Setup

```bash
cat > /tmp/trap.sh <<'EOF'
#!/bin/sh
trap 'echo "got TERM"; exit 0' TERM
trap 'echo "got HUP"; echo reloaded' HUP
trap 'echo "got INT"; exit 0' INT
echo "pid $$ ready"
while :; do sleep 1; done
EOF
chmod +x /tmp/trap.sh
```

## Tasks

1. Run the script in the background and note its PID.
2. Send `SIGHUP` and observe the reload message.
3. Send `SIGTERM` and confirm a clean exit.
4. Start it again and send `SIGKILL`; explain why no handler message appears.
5. Send `SIGSTOP` then `SIGCONT` and show the state change in `ps`.

## Hints

<details>
<summary>Hint 1</summary>

`kill -HUP` prints the same as `kill -1`; `kill -l` lists the numbers.

</details>

<details>
<summary>Hint 2</summary>

`ps -o pid,stat,cmd -p PID` shows `T` for a stopped process.

</details>

## Verification

```bash
/tmp/trap.sh & p=$!; sleep 1
kill -HUP $p; sleep 1
kill -TERM $p; sleep 1; ps -p $p >/dev/null 2>&1 || echo "exited cleanly"
/tmp/trap.sh & p=$!; sleep 1; kill -STOP $p; ps -o stat= -p $p; kill -CONT $p; kill -9 $p
```

Expected: the reload message, a clean exit after `TERM`, `T` while stopped, and no handler output after `KILL`.

## Solution

The script catches `HUP`, `TERM` and `INT`, so those produce messages. `KILL` is handled by the kernel and never reaches the process, so nothing is printed and the process simply disappears. `STOP` shows as `T` in the state column and `CONT` resumes it.

## Cleanup

```bash
rm -f /tmp/trap.sh
```
