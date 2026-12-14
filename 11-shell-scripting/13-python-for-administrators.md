---
title: Python for administrators
module: 11
lesson: 13
difficulty: intermediate
time: 30 minutes
prerequisites: [11-12]
---

# Python for administrators

| | |
|---|---|
| Difficulty | Intermediate |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 11.12 |

## What you will be able to do

- Decide when a task has outgrown shell.
- Use a virtual environment so system packages stay untouched.
- Read files and run commands from Python safely.
- Write a script with `argparse` instead of parsing `$1` by hand.

## Why it matters

Shell is excellent at gluing commands and terrible at data structures, error handling and JSON. The moment a script needs to parse structured data, deal with many edge cases, or be maintained by someone else, Python is the better tool.

## In plain language

Python gives you real variables, exceptions and libraries. It also gives you a startup cost and a dependency to manage, which is why both languages exist.

## Technically

`pathlib` replaces string path juggling; `subprocess.run(..., check=True, capture_output=True)` replaces backticks with real error handling; `argparse` replaces `getopts` and validates types. `json` handles structured data in one line.

A virtual environment (`python3 -m venv`) isolates packages; system Python must not be modified on modern distributions.

## Diagram

```mermaid
flowchart LR
    T[task] --> Q{needs data structures or JSON?}
    Q -->|yes| P[Python]
    Q -->|no| S[shell]
```

Choose by the shape of the data, not by preference.

## Commands

### The script that was verified here

```python
import argparse, pathlib, subprocess, sys


def disk_use(path: str) -> str:
    out = subprocess.run(["df", "-h", path], capture_output=True, text=True, check=True)
    return out.stdout.splitlines()[-1].split()[4]


def main() -> int:
    p = argparse.ArgumentParser(description="small report")
    p.add_argument("path", type=pathlib.Path, nargs="?", default=pathlib.Path("/"))
    p.add_argument("-v", "--verbose", action="store_true")
    a = p.parse_args()
    if not a.path.exists():
        print(f"no such path: {a.path}", file=sys.stderr)
        return 2
    kind = "dir" if a.path.is_dir() else "file"
    print(f"path={a.path} type={kind}")
    print(f"used={disk_use(str(a.path))}")
    if a.verbose:
        n = len(list(a.path.iterdir())) if a.path.is_dir() else 1
        print(f"entries={n}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

```text
path=/ type=dir
used=2%
entries=23
exit=0
no such path: /nonexistent
exit=2
```

Line by line: `argparse` gives `--help` and type conversion for free; `pathlib.Path` makes the existence check and iteration readable; `subprocess.run(check=True)` raises on failure instead of silently continuing; `raise SystemExit(main())` turns the return value into the process exit code, which is what cron and monitoring read.

### The environment

```bash
python3 -m venv venv && . venv/bin/activate && python3 -V && command -v python3 && deactivate
```

```text
/lab/venv/bin/python3
```

Line by line: inside the environment, `python3` resolves to the copy in `venv/bin`, so packages installed with `pip` land there and not in the system.

## Files and configuration

| Path | Purpose |
|---|---|
| `venv/` | Isolated environment |
| `requirements.txt` | Pinned dependencies |
| `pyproject.toml` | Modern project metadata |
| `~/.config/` | Per-user configuration |
| `sys.exit(N)` | Exit code |

## Guided walkthrough

1. Create and verify an environment.

   ```bash
   python3 -m venv /tmp/v && /tmp/v/bin/python3 -c 'import sys; print(sys.prefix)'
   ```

2. Read a file line by line.

   ```python
   from pathlib import Path
   for line in Path("/etc/hostname").read_text().splitlines():
       print(line)
   ```

3. Run a command and check it.

   ```python
   import subprocess
   r = subprocess.run(["df", "-h", "/"], capture_output=True, text=True, check=True)
   print(r.stdout.splitlines()[-1])
   ```

4. Parse JSON instead of grepping it.

   ```python
   import json
   data = json.loads('{"a": [1, 2]}')
   print(data["a"][1])
   ```

## Common mistakes

### Installing packages with system pip

Cause: it is the shortest command.

Fix: use a venv, or `pip install --user`. Modern distributions refuse system installs for good reason.

### `subprocess` without `check=True`

Cause: it looks like it worked.

Fix: `check=True`, or inspect `returncode` explicitly.

### `shell=True` with user input

Cause: it is convenient for pipelines.

Fix: pass a list of arguments; `shell=True` is command injection waiting to happen.

### Rewriting everything in Python

Cause: Python feels tidier.

Fix: a five-line pipeline does not need a program with dependencies. Choose by task shape.

## Security notes

- `shell=True` with any external input is a command injection; use argument lists.
- Virtual environments can be tampered with; a venv owned by another user is a supply chain risk.
- `pickle` deserialises code; never unpickle untrusted data. Use JSON.
- Secrets in environment variables are visible to root; read them from a file with restrictive permissions.

## Who uses this

- System administrators: data-heavy automation.
- DevOps engineers: tooling and API clients.
- Network engineers: configuration parsing.
- Security practitioners: analysis and tooling.
- Support staff: understanding when to escalate a script.

## Debian and RHEL differences

| Item | Debian family | RHEL family |
|---|---|---|
| `python3-venv` | package | `python3` includes venv |
| System pip restriction | PEP 668 enforced | enforced |
| Default version | 3.13+ on 26.04 | 3.12 on RHEL 10 |

## Exercises

**Beginner.** Create a venv, run a one-line Python command inside it, and show which interpreter is used.

**Intermediate.** Write a script with `argparse` that takes a path and prints its size in bytes, returning 2 for a missing path.

**Challenge.** Take a shell script you wrote that parses structured output with `awk`, rewrite it in Python, and state which version you would keep and why.

## Knowledge check

1. When is Python the better choice?
2. Why a virtual environment?
3. What does `check=True` do?
4. Why avoid `shell=True`?
5. How does a Python script return an exit code?

## Summary and further reading

Python for structured data, real error handling and libraries; shell for gluing commands. Isolate dependencies, pass argument lists, and return meaningful exit codes.

- `man 1 python3`, `man 1 python3-venv`
- Python docs: <https://docs.python.org/3/library/subprocess.html>

## Navigation

Previous: [systemd timers for scripts](12-systemd-timers-for-scripts.md)
Next: [Practical scripts, part one](14-practical-scripts-part-1.md)
Module: [Module 11 overview](README.md)
