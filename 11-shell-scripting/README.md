# Module 11: Shell scripting

Automate administrative work with readable, safe scripts, then schedule them and extend into Python where shell is the wrong tool.

## Objectives

By the end of this module you can:

- Write scripts that survive spaces, empty variables and hostile filenames.
- Handle errors so a failure stops the script instead of half-completing it.
- Debug with a trace and lint with ShellCheck.
- Schedule work with cron or a systemd timer, without overlapping runs.
- Recognise when to stop writing shell and write Python instead.

## Prerequisites

- Module 10

## Time

About 17 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [Shebang and execution](01-shebang-and-execution.md) | `#!`, execute bit, interpreter errors |
| 02 | [Variables and quoting](02-variables-and-quoting.md) | quoting rules, export, defaults |
| 03 | [Arguments and exit codes](03-arguments-and-exit-codes.md) | `$@`, `getopts`, status codes |
| 04 | [Conditionals and tests](04-conditionals-and-tests.md) | `[ ]`, `[[ ]]`, `case` |
| 05 | [Loops](05-loops.md) | globs, `read`, `find -print0` |
| 06 | [Functions](06-functions.md) | scope, output versus status |
| 07 | [Arrays](07-arrays.md) | indexed, associative, quoting |
| 08 | [User input with read](08-user-input-and-read.md) | prompts, secrets, timeouts |
| 09 | [Error handling and set options](09-error-handling-and-set-options.md) | `set -euo pipefail`, traps |
| 10 | [Debugging and ShellCheck](10-debugging-and-shellcheck.md) | `bash -x`, rule categories |
| 11 | [cron and at](11-cron-and-at.md) | schedules, environment, locking |
| 12 | [systemd timers for scripts](12-systemd-timers-for-scripts.md) | unit pairs, persistence |
| 13 | [Python for administrators](13-python-for-administrators.md) | venvs, pathlib, subprocess, argparse |
| 14 | [Practical scripts, part one](14-practical-scripts-part-1.md) | ten working scripts |
| 15 | [Practical scripts, part two](15-practical-scripts-part-2.md) | ten mutating scripts with guards |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Write, harden and lint](labs/lab-01-first-script.md) | a script that passes ShellCheck and exits meaningfully |
| [Lab 02: Argument-driven tool](labs/lab-02-argument-driven-tool.md) | options, validation, usage, exit codes |
| [Lab 03: Schedule with a timer](labs/lab-03-schedule-with-a-timer.md) | a logged, persistent, non-overlapping job |
| [Lab 04: Review a broken script](labs/lab-04-script-review.md) | eight bugs found and fixed |

## Assessment

- [Exercises](exercises.md): fourteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 12: Servers and services](../12-servers-and-services/README.md). Feeds projects 04, 06 and 10.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
