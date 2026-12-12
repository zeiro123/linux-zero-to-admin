---
title: How to use this repository
module: 00
lesson: 01
difficulty: beginner
time: 20 minutes
prerequisites: []
---

# How to use this repository

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 20 minutes |
| Prerequisites | None |

## What you will be able to do

- Find any topic in the repository without reading it end to end.
- Work through a lesson in the order its author intended.
- Record your progress so that a gap of two weeks does not send you back to the start.
- Set a study rhythm you can keep for twenty-four weeks.

## Why it matters

A support technician is handed a shared drive with four hundred documents, no index and three files called `notes-final-2`. They spend a week reading the wrong things and still cannot reset a password safely. The problem is not the material, it is the absence of order. This repository is arranged so that every lesson assumes only what came before it, and so that the answer to "what should I read next" is always one line long.

## In plain language

Building a house has an order. Foundations, then walls, then plumbing and wiring, then the roof. You can learn about roofs first, and you will understand the words, but you will not be able to build one.

Linux is the same. Copying a file is easy to learn before you understand what a path is, but you will not remember it, and you will not be able to fix it when it breaks. The order here is deliberate: each lesson uses only commands and ideas you have already met.

## Technically

The repository has three layers.

1. **Modules.** Seventeen folders, numbered `00` to `16`. A module is one subject, such as filesystems or networking.
2. **Lessons.** Numbered files inside a module, for example `04-ls-cd-pwd.md`. A lesson follows a fixed seventeen-part template: what you will be able to do, why it matters, a plain explanation, a technical explanation, a diagram, commands with real output, a walkthrough, common mistakes, security notes, role notes, distribution differences, exercises, a knowledge check, and a summary.
3. **Assessment.** Every module has labs, `exercises.md`, `solutions.md`, `quiz.md` and `cheatsheet.md`.

Each lesson declares three things in its front matter (the block between `---` lines at the top): difficulty, estimated time, and the lessons it depends on. Difficulty is `beginner`, `intermediate` or `advanced`. Time is reading and walkthrough time, not exercises.

`CURRICULUM.md` lists every lesson and the topics it covers. `PROGRESS.md` lists every file that should exist and whether it does. The second file is the honest one: a lesson that is planned but not written is unticked, never described as finished.

## Diagram

```mermaid
flowchart TD
    R[Repository] --> C[CURRICULUM.md scope]
    R --> P[PROGRESS.md state]
    R --> M[Module folder]
    M --> L[Lessons in order]
    L --> W[Walkthrough in a lab]
    W --> X[Exercises]
    X --> S[Solutions and quiz]
    S --> PR[Project]
    PR --> R2[Next module]
```

The diagram shows the loop that matters: a module is not finished when you have read it, but when you have done the walkthrough, attempted the exercises, checked the solutions and used the knowledge in a lab.

## Commands

### git clone

Purpose: copy the repository to your machine with its history.

Syntax: `git clone <url> [directory]`

| Part | Meaning |
|---|---|
| `git` | The version control program |
| `clone` | The subcommand that copies a remote repository |
| `<url>` | The address of the repository |
| `[directory]` | Optional local folder name; defaults to the repository name |

Example, cloning into the current directory:

```bash
git clone https://github.com/zeiro123/linux-zero-to-admin.git
cd linux-zero-to-admin
```

Output, captured on the lab system:

```text
Cloning into 'linux-zero-to-admin'...
```

Line by line: there is one line because this clone is small and Git was not writing to a terminal. When Git writes progress it does so only to a terminal, and you would then also see `remote: Enumerating objects`, `Receiving objects` and `Resolving deltas` lines with counts and speeds. A short, quiet clone is normal, not a failure. Confirm success by listing the folder and checking that `CURRICULUM.md` and `PROGRESS.md` are present.

If the repository is private, Git asks for credentials. This course never needs your password inside a lesson file; use your own Git client's normal authentication.

### git log

Purpose: see what changed and when.

Syntax: `git log [options]`

```bash
git log --oneline -5
```

Common options:

| Option | Effect |
|---|---|
| `--oneline` | One line per commit |
| `-5` | Show only the five most recent commits |

Output:

```text
0737ebc Phase 0: curriculum and progress plan
```

Your output will show more commits than this if the repository has moved on. Each line is: short hash, then the commit subject.

### bash scripts/check-progress.sh

Purpose: report how much of the repository exists, by counting ticked items in `PROGRESS.md`.

```bash
bash scripts/check-progress.sh
```

Output, captured while the repository was partway through its build:

```text
progress: 6 of 536 file items complete
progress check passed
```

The counts change as work is added, so your numbers will differ. The second line matters more than the first: the script fails if `PROGRESS.md` ticks a file that does not exist.

## Files and configuration

| Path | Purpose |
|---|---|
| `README.md` | What the repository is, who it is for, and the module table |
| `CURRICULUM.md` | Every module, lesson and topic; the authority on scope |
| `PROGRESS.md` | Every file that should exist, with a checkbox |
| `MAINTAINERS/STYLE-GUIDE.md` | How lessons are written; read it if you contribute |
| `MAINTAINERS/OPEN-ISSUES.md` | What is unverified or missing, stated plainly |
| `templates/` | The blank forms lessons, labs and projects start from |
| `scripts/` | Checks that run locally and in CI |
| `labs-environment/` | Container and virtual machine recipes |
| `NN-module-name/` | One folder per module, each with `README.md` and lessons |

## Guided walkthrough

You need a terminal and the repository cloned. Nothing here changes your system.

1. Enter the repository:

   ```bash
   cd linux-zero-to-admin
   ```

2. List the top level. You should see the module folders, `README.md`, `CURRICULUM.md`, `PROGRESS.md` and the support folders.

   ```bash
   ls
   ```

3. Read the scope of module 00 without editing it. In `less`, press `q` to quit.

   ```bash
   less CURRICULUM.md
   ```

4. Find the module 00 section by searching inside `less`. Type `/Module 00` and press Enter; `n` jumps to the next match.

5. Open the progress file and find the first unchecked box. That is the next piece of work, whether you are writing the repository or studying it.

   ```bash
   less PROGRESS.md
   ```

6. Confirm which lessons exist in module 00 right now.

   ```bash
   ls 00-getting-started
   ```

7. Run the progress check to see the repository's own view of its state.

   ```bash
   bash scripts/check-progress.sh
   ```

## Common mistakes

### `fatal: repository '...' not found`

Cause: a typo in the URL, or you are not authenticated to a private repository. The message quotes the address you supplied, abbreviated here.

Fix: copy the URL from the repository page, and check that your Git client is signed in. Cloning over HTTPS a private repository requires a personal access token or an SSH key, not your account password.

### `bash: scripts/check-progress.sh: No such file or directory`

Cause: you are not in the repository root.

Fix: run `pwd` and confirm it ends with `linux-zero-to-admin`. Then run the command again. All scripts in this repository expect to be run from the root or to locate the root themselves; this one expects the root.

### Reading a module in the wrong order

Cause: jumping to the interesting lesson. It always feels faster.

Fix: follow the lesson numbers. The prerequisite line in each lesson exists because the author had to use an earlier command to write it.

## Security notes

- Read any script before you run it, including the ones here. These checks only read files and count lines, but that is a claim you should verify rather than trust.
- Never paste commands from a search result or a chat window into a privileged shell without understanding them. The habit starts now, when the stakes are low.
- If a lesson tells you to change a system setting, it says so in the sentence above the command block. If it does not, treat that as a bug and report it.

## Who uses this

- System administrators: keep a personal runbook in the same structure, module by subject, lesson by task.
- DevOps engineers: the lab and progress discipline transfers directly to change management.
- Network engineers: modules 09 and 15 are written for you specifically.
- Security practitioners: the security module assumes you can already read a shell; start at module 02.
- Support staff: modules 00 to 07 plus 16 are the shortest useful path to escalation confidence.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| Install Git | `sudo apt install git` | `sudo dnf install git` |
| Install Python 3 | `sudo apt install python3` | `sudo dnf install python3` |
| Man pages | `man-db` and `manpages` packages | `man-db` and `man-pages` packages |
| Repository root detection | `pwd` works the same | `pwd` works the same |

The commands in this lesson are identical on both families; only package installation differs.

## Exercises

**Beginner.** Clone the repository, enter it, and list the module folders only, using a wildcard. Write down how many modules exist.

**Intermediate.** Use `git log` to find the first commit in the repository. Read its message. What does it say was added?

**Challenge.** Find, without opening `CURRICULUM.md` in an editor, which module covers Kerberos-adjacent directory services. Write the command you used and the answer.

## Knowledge check

1. What is the difference between `CURRICULUM.md` and `PROGRESS.md`?
2. Where does a lesson state the lessons it depends on?
3. What are the three difficulty values used in this repository?
4. What does a ticked box in `PROGRESS.md` promise?
5. Why does the repository check for dead internal links in CI rather than by hand?

## Summary and further reading

This repository is a course with a fixed reading order, a stated scope and a public statement of what is unfinished. Each module contains lessons, labs and assessment; each lesson follows the same seventeen-part structure so that you always know where to look for the commands, the explanation or the exercises.

- Git documentation: <https://git-scm.com/doc>
- Pro Git, free online: <https://git-scm.com/book/en/v2>
- GitHub documentation on cloning a repository: <https://docs.github.com/en/repositories/creating-and-managing-repositories/cloning-a-repository>

## Navigation

Previous: [Module 00 overview](README.md)
Next: [What a lab is and why you need one](02-what-a-lab-is-and-why-you-need-one.md)
Module: [Module 00 overview](README.md)
