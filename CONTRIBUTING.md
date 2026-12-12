# Contributing

## Before you start

- Read `MAINTAINERS/STYLE-GUIDE.md`. It is the rulebook, not a suggestion.
- Read `CURRICULUM.md` for the scope and `PROGRESS.md` for what is outstanding.
- One pull request per module. Do not mix a lesson with a tooling change.

## The rules that get a pull request rejected

1. Emoji anywhere: text, headings, code, commit messages, diagrams.
2. Command output that was not produced by running the command.
3. A version number, exam code, price or link that was not checked on an official page.
4. Credentials, real organisation addresses, employer or client information.
5. Two new ideas in one command without explaining each first.
6. American spelling. The course uses British English.
7. A lesson missing any of the seventeen sections, or with them out of order.

## Workflow

```bash
git switch -c module-03-text-and-streams
# write, run, capture
bash scripts/lint.sh
git add -A
git commit -m "Module 03: lessons 01 to 06"
git push -u origin module-03-text-and-streams
gh pr create --fill
```

Commit messages: a short imperative subject, then a body explaining what was verified. Present tense, no emoji, no issue numbers in the subject.

## Adding a lab

Follow `templates/LAB-TEMPLATE.md`. A lab needs a goal, a scenario, a reproducible setup, tasks, hints, a verification command and a cleanup section. If the lab cannot be verified by a command, it is not a lab, it is an exercise.

## Adding a command to a lesson

Run it in the lab first. Paste the real output. Explain the output line by line, including blank-looking lines and exit codes. If the output varies by distribution or version, say so and show both.

## Screenshots

Do not add a screenshot you did not take. If a screenshot is needed, add an entry to `MAINTAINERS/MISSING-SCREENSHOTS.md` with exact steps so the owner can capture it.

## Review

A reviewer checks: commands run, output honest, sections complete, links resolve, no emoji, no secrets, difficulty jumps absent, and `PROGRESS.md` updated in the same pull request.
