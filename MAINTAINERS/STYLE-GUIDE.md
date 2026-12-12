# Style guide

Every file in this repository follows this guide. It exists so that 217 lessons read as one voice and so that a reviewer can reject a lesson on evidence rather than taste.

## 1. Voice

- British English: organisation, licence, behaviour, practise (verb) but practice (noun), analyse, centre.
- Second person for instructions ("run the command"), first person plural only for shared reasoning ("we need to know which process holds the file").
- Short sentences. One idea per sentence.
- Present tense. "The kernel writes the entry", not "the kernel will write the entry".
- No marketing language: no "powerful", "seamless", "simply", "just", "obviously", "of course".
- Never blame the reader. "This fails because the file is missing", not "you forgot the file".
- Define every technical term the first time it appears, in the sentence where it appears.

## 2. Lesson structure

Seventeen parts, in this order, with these exact headings. The checker enforces the headings and their order.

| # | Part | Heading |
|---|---|---|
| 1 | Title, difficulty, time, prerequisites | H1 plus front matter plus a metadata table |
| 2 | What you will be able to do | `## What you will be able to do` |
| 3 | Why it matters | `## Why it matters` |
| 4 | Plain language | `## In plain language` |
| 5 | Technical explanation | `## Technically` |
| 6 | Diagram | `## Diagram` |
| 7 | Commands | `## Commands` |
| 8 | Files and configuration | `## Files and configuration` |
| 9 | Guided walkthrough | `## Guided walkthrough` |
| 10 | Common mistakes | `## Common mistakes` |
| 11 | Security notes | `## Security notes` |
| 12 | Roles | `## Who uses this` |
| 13 | Distribution differences | `## Debian and RHEL differences` |
| 14 | Exercises | `## Exercises` |
| 15 | Knowledge check | `## Knowledge check` |
| 16 | Summary and further reading | `## Summary and further reading` |
| 17 | Links | `## Navigation` |

Front matter is mandatory:

```yaml
---
title: The prompt and command syntax
module: 01
lesson: 08
difficulty: beginner
time: 25 minutes
prerequisites: [01-07]
---
```

Difficulty is one of `beginner`, `intermediate`, `advanced`. Time is the reading and walkthrough time, not the exercises.

## 3. Introducing ideas

One new idea per command. The teaching order for a command is always:

1. What problem it solves, in plain language.
2. Its name and syntax.
3. What each part of the syntax means.
4. The simplest example.
5. The real output.
6. What the output means, line by line.
7. One common option, then another.

Never show `cat file > output` before `cat`, `>` and here documents have each been taught. If a lesson needs three tools at once, that is a sign it belongs in a later module.

## 4. Code blocks

- Every block has a language tag: `bash`, `console`, `text`, `yaml`, `ini`, `nginx`, `sql`, `python`, `mermaid`, `dockerfile`.
- Commands go in `bash` blocks. Output goes in a separate `text` block. Never mix them in one block.
- Prompts are not typed into `bash` blocks. If a prompt is essential to show who runs the command, use a `console` block and show `$` for a normal user and `#` for root, but prefer stating "run as root" in the sentence above.
- Lines are copy-pasteable: no trailing backslash continuation unless the command truly needs it, no smart quotes, no angle brackets except where they denote a placeholder, and every placeholder is explained immediately below the block.
- Commands that change a system are marked in the sentence before them: "This changes the system", or "This destroys data".
- A command that needs root says so explicitly: "Run as root", or show `sudo` and explain why it is needed.

## 5. Output

- Output is pasted from a real run, in a `text` block.
- Long output is trimmed with an explicit marker line: `... (12 lines omitted) ...`, never silently.
- Hostnames, users and addresses in captures are generic: `lab`, `student`, documentation ranges only.
- Every output block is followed by an explanation of what matters in it, including the confusing parts: column alignment, blank fields, exit status.
- Where output varies by version, say which system the capture came from, with the exact version string.

## 6. Diagrams

- Mermaid inside the lesson whenever the subject is flow, hierarchy, sequence or state.
- Keep node labels short; move detail into the text.
- Direction: `flowchart LR` for processes, `flowchart TD` for hierarchy, `sequenceDiagram` for protocol exchanges, `stateDiagram-v2` for states.
- Test in both GitHub themes. Avoid fills that assume a white background; use default theme colours or explicit colours that contrast in both.
- Alt text is a sentence under the block: what the diagram shows and why.

## 7. Files and configuration

- Show the file path first, then its purpose, then the field table.
- Every field gets a row: name, meaning, typical value, and what breaks if it is wrong.
- Never show a whole file when three lines matter; show the three lines and say what surrounds them.

## 8. Safety marking

Three levels, used consistently:

| Marker | Meaning | Example |
|---|---|---|
| Read-only | Changes nothing | `ls`, `cat`, `ps` |
| Changes the system | Reversible with effort | `systemctl restart`, `chmod` |
| Destroys data | Not reversible without a backup | `rm -rf`, `mkfs`, `dd` |

Destructive commands are stated as such in the sentence before the block, and the lesson explains how to take a snapshot first.

## 9. Exercises

Three tiers per lesson: beginner (one step from the walkthrough), intermediate (combine two lessons), challenge (a realistic problem, no recipe). Answers live in the module `solutions.md`, never in the lesson.

## 10. Cross-links

- Relative links only, no absolute repository URLs, so forks work.
- Every lesson links previous, next and the module README.
- A concept introduced elsewhere is linked on first use: `../02-filesystem-and-files/10-inodes-and-how-files-are-stored.md`.
- Links to external documentation go at the end, in "Summary and further reading", and are checked by CI.

## 11. Naming

- Modules: `NN-kebab-case`
- Lessons: `NN-kebab-case.md`
- Labs: `lab-NN-kebab-case.md`
- Captures: `assets/captures/<module>/<lesson>-<name>.gif`
- Tape files: `scripts/captures/<module>.tape`

## 12. What not to write

- No emoji, no decorative Unicode, no smart quotes, no en dashes where a hyphen will do.
- No "as we all know", no jokes at the reader's expense, no references to a specific employer or product unless the lesson is about that product.
- No placeholder text of any kind, including notices that a section will be added later. If it is not written, it is not linked.
- Quizzes number questions continuously across sections, so the ordered-list prefix rule is disabled in `.markdownlint.json`; the numbering is the reader's map to `solutions.md`.
