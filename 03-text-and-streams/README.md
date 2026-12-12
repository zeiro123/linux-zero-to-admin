# Module 03: Text and streams

Treat everything as a stream: read it, filter it, reshape it, send it somewhere useful. This module carries more day-to-day value than any other, because most administration is text processing.

## Objectives

By the end of this module you can:

- Read, search and reshape text with the standard tools.
- Redirect and pipe streams, and explain what each file descriptor carries.
- Write regular expressions that match what you intend, and test them.
- Edit files confidently in both nano and vim.

## Prerequisites

- Module 02

## Time

About 17 hours for lessons and labs at an average pace.

## Lessons

| # | Lesson | Topics |
|---|---|---|
| 01 | [cat, tac, nl and less](01-cat-tac-nl-and-less.md) | paging versus printing; numbering; invisible characters |
| 02 | [head, tail and following logs](02-head-tail-and-following-logs.md) | first and last lines; `-f` versus `-F`; rotation |
| 03 | [echo, printf and escaping](03-echo-printf-and-escaping.md) | why `printf` is predictable; formats; escapes |
| 04 | [Standard input, output and error](04-stdin-stdout-stderr.md) | descriptors 0, 1, 2; buffering; `/dev/null` |
| 05 | [Redirection](05-redirection.md) | `>`, `>>`, `2>&1`; evaluation order; noclobber |
| 06 | [Pipes](06-pipes.md) | top-N reports; exit status; `pipefail`; subshells |
| 07 | [Here documents and here strings](07-here-documents-and-here-strings.md) | quoted delimiters; `<<-`; `<<<` |
| 08 | [tee and xargs](08-tee-and-xargs.md) | copying a stream; NUL-separated filenames |
| 09 | [grep and regular expressions](09-grep-and-basic-regular-expressions.md) | BRE and ERE; anchors; exit status |
| 10 | [sed](10-sed-stream-editing.md) | substitution; addresses; in-place editing |
| 11 | [awk](11-awk-field-processing.md) | fields; patterns; totals; formatted output |
| 12 | [cut, sort, uniq, tr, wc and diff](12-cut-sort-uniq-tr-wc-diff.md) | columns; ordering; counting; comparison |
| 13 | [nano](13-nano.md) | the editor with visible keys |
| 14 | [vim](14-vim.md) | modes; operators and motions; recovery |

## Labs

| Lab | What it builds |
|---|---|
| [Lab 01: Log triage](labs/lab-01-log-triage.md) | six questions answered with pipelines |
| [Lab 02: Text report](labs/lab-02-text-report.md) | an aligned, reproducible report |
| [Lab 03: sed and awk rewrite](labs/lab-03-sed-awk-rewrite.md) | a reversible configuration change |
| [Lab 04: vim rescue](labs/lab-04-vim-rescue.md) | a broken file repaired with one editor |

## Assessment

- [Exercises](exercises.md): sixteen tasks, three tiers
- [Solutions](solutions.md): worked answers, including the quiz
- [Quiz](quiz.md): twenty questions
- [Cheat sheet](cheatsheet.md): one page of commands

## What comes next

[Module 04: Users and groups](../04-users-and-groups/README.md). Feeds project 04.

Back to the [repository overview](../README.md) or the [curriculum](../CURRICULUM.md).
