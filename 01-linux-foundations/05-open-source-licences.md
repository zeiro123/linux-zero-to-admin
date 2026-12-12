---
title: Open-source licences
module: 01
lesson: 05
difficulty: beginner
time: 30 minutes
prerequisites: [01-02]
---

# Open-source licences

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.02 |

## What you will be able to do

- Read a package's licence and say what it obliges you to do.
- Distinguish copyleft from permissive licences without looking them up.
- Explain what the GPL requires when you distribute modified software.
- Recognise the licence questions that need a lawyer rather than an administrator.

## Why it matters

An engineer copies a GPL-licensed library into a product, ships it, and the company later has to publish source it intended to keep private. The technical work was correct; the licence question was never asked.

The reverse also happens: a team avoids a permissively licensed tool because someone assumed "open source" meant "viral". Both mistakes cost money, and both are avoidable with one hour of understanding.

## In plain language

A licence is the permission slip. Without one, copying is not allowed, even if the code is published on the internet.

Some slips say: use this however you like, just credit me. Others say: use it, change it, but if you pass it on, pass on the same freedoms, including your changes.

Neither is unfriendly. They are different answers to "what happens when someone builds on this".

## Technically

Copyright gives the author exclusive rights. A **licence** grants permissions under conditions. Open-source licences grant the freedoms to use, study, modify and redistribute, with conditions that vary.

| Licence | Type | Main obligation | Patent grant |
|---|---|---|---|
| MIT | Permissive | Keep the copyright notice and permission text | Not explicit |
| BSD-2 and BSD-3 | Permissive | Keep the notice; BSD-3 adds no endorsement by name | Not explicit |
| Apache 2.0 | Permissive | Keep notices, state changes, include NOTICE file | Yes, explicit |
| GPLv2 | Strong copyleft | Distribute source of the whole derived work under GPLv2 | Implied, disputed |
| GPLv3 | Strong copyleft | As v2, plus anti-tivoisation and explicit patent grant | Yes |
| LGPLv2.1 and v3 | Weak copyleft | Modifications to the library itself stay LGPL; linking is permitted | v3 yes |
| AGPLv3 | Strong copyleft with network clause | Source must be offered to users interacting over a network | Yes |
| MPL 2.0 | Weak copyleft, file level | Modified files stay MPL; larger work may use other terms | Yes |
| Unlicense, CC0 | Public-domain dedication | None | Not applicable |

Two words carry most of the weight. **Copyleft** means the licence travels with the work: derivative distributions must use the same licence. **Permissive** means the licence travels as a notice: you must credit, and you may relicense your own work.

Licence **compatibility** matters when combining code: GPLv2 and Apache 2.0 have a known incompatibility, which is why some projects are GPLv2-only by design. This is a legal question with a technical shape; the administrator's job is to notice it, not to decide it alone.

## Diagram

```mermaid
flowchart TD
    A[You receive code] --> B{Licence?}
    B -->|MIT or BSD| C[Keep notice, use freely]
    B -->|Apache 2.0| D[Keep notices and NOTICE, state changes]
    B -->|GPL| E{Distributing?}
    E -->|No, internal use| F[No source obligation to third parties]
    E -->|Yes| G[Provide source under the same licence]
    B -->|AGPL| H[Offer source to network users too]
    B -->|Unknown| I[Stop: no permission granted]
```

The branch that surprises people is "internal use": obligations under the GPL trigger on distribution, not on use. The AGPL deliberately closes that gap for network services.

## Commands

### Reading the licence of an installed package

Purpose: find out what you actually installed, from the package itself.

```bash
head -20 /usr/share/doc/coreutils-from-uutils/copyright
```

Debian-family packages carry a `copyright` file that names the licence and often includes the full text. On the RHEL family the equivalent is a `LICENSE` file under `/usr/share/licenses/<package>/`. The package metadata also records it: `dpkg -s <package> | grep -i license` or `rpm -qi <package>`.

Reading the file beats trusting memory. Projects change licences, and a distribution may ship a fork under different terms.

### SPDX identifiers

Purpose: the short names used in metadata and dependency reports.

Examples: `MIT`, `Apache-2.0`, `GPL-2.0-only`, `GPL-3.0-or-later`, `AGPL-3.0-only`, `LGPL-2.1-or-later`, `BSD-3-Clause`, `MPL-2.0`. The `-only` and `-or-later` suffix is legally significant: it decides whether the recipient may choose a later version of the licence.

## Files and configuration

| Path | Purpose |
|---|---|
| `/usr/share/doc/<pkg>/copyright` | Debian-family licence statement per package |
| `/usr/share/common-licenses/` | Full texts of the common licences |
| `/usr/share/licenses/<pkg>/` | RHEL-family licence files |
| `LICENSE`, `COPYING`, `NOTICE` in source trees | The project's own statement |

The **NOTICE** file matters for Apache 2.0: if the project ships one, redistributors must include its contents.

## Guided walkthrough

1. Choose a package you use daily and read its licence statement.

   ```bash
   dpkg -s bash | grep -i '^License'
   head -15 /usr/share/doc/bash/copyright
   ```

2. Repeat for a permissively licensed tool and compare the wording.

   ```bash
   head -15 /usr/share/doc/curl/copyright
   ```

3. Write down, for each, whether it is copyleft or permissive.

4. Find the SPDX identifier if the package metadata provides one.

5. For each package, answer: if you modified it and shipped it to a customer, what would you have to publish?

## Common mistakes

### Assuming "open source" means "no conditions"

Cause: code is public, so it feels free of obligation.

Fix: every licence has conditions; the permissive ones are simply easier to satisfy. Read the file before redistributing.

### Treating GPL obligations as triggered by internal use

Cause: fear of the licence inside a company.

Fix: obligations attach to distribution. Running GPL software internally, including in containers, does not require publishing anything to third parties.

### Forgetting the AGPL for a network service

Cause: assuming no distribution means no obligation.

Fix: if users interact with a modified AGPL service over a network, they must be offered the source.

### Assuming a licence answer from a blog post

Cause: licence questions look like technical questions.

Fix: read the licence text, check the project's own statement, and escalate to legal for anything that reaches a customer.

## Security notes

- A licence is not a security control. Audit and provenance are separate; an MIT licence says nothing about whether the code is safe.
- Supply-chain review combines licence, source, signature and maintenance status. A permissive licence on an abandoned package is still a risk.
- Some proprietary licences forbid security testing. Read terms before you scan a third-party binary.

## Who uses this

- System administrators: licence inventory is part of software asset management.
- DevOps engineers: licence scanning belongs in the build pipeline.
- Network engineers: appliance firmware often includes GPL code, with source-offer obligations.
- Security practitioners: SBOMs record licences as well as components.
- Support staff: "can we use this tool at work" is a licence question before it is a technical one.

## Debian and RHEL differences

| Question | Debian family | RHEL family |
|---|---|---|
| Licence file | `/usr/share/doc/<pkg>/copyright` | `/usr/share/licenses/<pkg>/` |
| Package metadata | `dpkg -s <pkg>` | `rpm -qi <pkg>` |
| Common texts | `/usr/share/common-licenses/` | Per-package files |

## Exercises

**Beginner.** Read the licence statement of two installed packages and classify each as permissive or copyleft.

**Intermediate.** Find one package on your system under Apache 2.0 and one under GPL. Write what you would have to do if you modified and distributed each.

**Challenge.** Your team wants to embed a GPLv2-only library in a product that also uses an Apache 2.0 component. Write the three questions you would take to legal, and explain why the administrator cannot answer them alone.

## Knowledge check

1. What is the difference between copyleft and permissive?
2. What does the GPL require when you distribute a modified work?
3. What does the AGPL add?
4. What is licence compatibility, and why does it matter?
5. Why is internal use different from distribution?

## Summary and further reading

Licences grant permission under conditions. Permissive licences ask for credit; copyleft licences ask for the same freedoms to travel with the work, and the AGPL extends that to network use. Read the file that ships with the software, and escalate anything that reaches a customer.

- GNU licence list with commentary: <https://www.gnu.org/licenses/license-list.html>
- SPDX licence list: <https://spdx.org/licenses/>
- Open Source Initiative: <https://opensource.org/licenses>

## Navigation

Previous: [Distribution families and release models](04-distribution-families-and-release-models.md)
Next: [Terminal, console, TTY and shell](06-terminal-console-tty-and-shell.md)
Module: [Module 01 overview](README.md)
