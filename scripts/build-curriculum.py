#!/usr/bin/env python3
"""Generate CURRICULUM.md from tools/curriculum-data.json.

Run after adding a lesson or publishing a module:

    python3 scripts/build-curriculum.py

Rules enforced here:
  * lesson entries are plain text until the lesson file exists, so the plan
    document never carries a dead link;
  * module links point at each module README, which always exists;
  * lab entries show the path in backticks rather than as a link until the
    lab file exists.
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "tools", "curriculum-data.json")
OUT = os.path.join(ROOT, "CURRICULUM.md")

CHEATSHEETS = [
    ("navigation-and-files", "Files, paths, globbing, links, find"),
    ("text-processing", "Pipes, redirection, grep, sed, awk, cut, sort"),
    ("users-and-permissions", "Accounts, sudo, modes, ACLs, capabilities"),
    ("processes-and-systemd", "Processes, signals, units, timers, journal"),
    ("packages-and-updates", "apt, dpkg, dnf, rpm, snap, flatpak"),
    ("storage-and-filesystems", "Disks, partitions, LVM, RAID, LUKS, fstab, NFS"),
    ("networking", "Addressing, routing, DNS, ip, ss, tcpdump"),
    ("remote-access-and-ssh", "Keys, config, hardening, rsync, tunnels, tmux"),
    ("bash-scripting", "Syntax, tests, loops, arrays, error handling"),
    ("security-and-firewalls", "nftables, ufw, firewalld, SELinux, auditd"),
    ("git-containers-ansible", "The DevOps daily drivers"),
]
REFERENCE = [
    ("glossary", "Every term defined in the course, alphabetically, with the lesson that introduces it"),
    ("command-index", "Every command taught, what it does, which lesson covers it"),
    ("filesystem-map", "The FHS as one annotated tree"),
    ("ports", "Well-known ports with the service, protocol and security note"),
    ("signals", "Signal numbers, default actions and appropriate use"),
    ("boot-parameters", "Kernel command line parameters worth knowing, with their effect"),
    ("exit-codes", "Shell and common program exit codes"),
]
RESOURCES = [
    ("official-documentation", "Man pages, vendor documentation and standards bodies, first because they are authoritative"),
    ("free-books", "Freely licensed books and long-form guides"),
    ("courses", "Free and paid courses with an honest note on what each is good for"),
    ("practice-platforms", "Sandboxes, challenge sites and exam simulators"),
    ("videos", "Talks and series worth the time, with duration"),
    ("certification-map", "Exam codes, objectives links and a module-by-module mapping for all four certifications"),
    ("link-check-log", "Every link with the date it was last verified and its status"),
]
ROLES = [
    ("sysadmin", "Modules 00 to 13 plus 15 and 16; projects 01, 02, 03, 08 and 12"),
    ("devops", "Modules 00 to 11, 14 and 15; projects 01, 09, 10 and 11"),
    ("security", "Modules 00 to 13 plus 15 and 16; projects 03, 05, 09 and 12"),
    ("networking", "Modules 00 to 10, 12 and 15; projects 05, 07 and 12"),
    ("support", "Modules 00 to 07, 09, 10 and 16; projects 01, 02 and 04"),
]


def exists(rel):
    return os.path.exists(os.path.join(ROOT, rel))


def build():
    data = json.load(open(DATA, encoding="utf-8"))
    mods = data["modules"]
    for m in mods:
        m["hours"] = round(len(m["lessons"]) + len(m["labs"]) * 0.75)
    tl = sum(len(m["lessons"]) for m in mods)
    tb = sum(len(m["labs"]) for m in mods)
    th = sum(m["hours"] for m in mods)

    L = []
    a = L.append
    a("# Curriculum")
    a("")
    a("Version 0.2. Generated from `tools/curriculum-data.json` by `scripts/build-curriculum.py`; edit the data and regenerate rather than editing this file by hand.")
    a("")
    a("This file is the single source of truth for what the repository teaches. Every module, lesson, lab and project is listed here. `PROGRESS.md` tracks which of them exist. If the two disagree, this file wins and `PROGRESS.md` is corrected.")
    a("")
    a("Lesson entries are plain text until the lesson file exists, so the plan never carries a dead link. Each module README links the lessons that are published.")
    a("")
    a("## 1. What this repository is")
    a("")
    a("A complete, self-contained course that takes a person with no Linux experience to a competent Linux administrator. It is not a command reference and not a certification cram sheet, although it prepares for four certifications. The work is organised as lessons that explain, labs that prove, and projects that combine.")
    a("")
    a("Target outcome: after the final project a reader can install and harden a Linux server, manage users, storage, networking and services, write and schedule scripts, diagnose a broken system, defend it against common attacks, and describe the design in writing.")
    a("")
    a("## 2. Who it is for")
    a("")
    a("- Complete beginners with no command-line experience.")
    a("- IT support staff moving towards system administration.")
    a("- Network and datacenter engineers who need Linux fluency.")
    a("- DevOps engineers who inherited servers they did not build.")
    a("- Security practitioners who need to understand what they are defending.")
    a("")
    a("Requirements: a computer that can run a virtual machine, 16 GB of RAM recommended, 60 GB of free disk. No prior Linux or programming experience is assumed.")
    a("")
    a("## 3. Design decisions")
    a("")
    a("| Area | Decision | Reason |")
    a("|---|---|---|")
    a("| Language | British English throughout | One spelling and one vocabulary, no mixed style |")
    a("| Baseline distributions | Ubuntu Server 26.04 LTS and Rocky Linux 10 | Current, free and widely deployed; together they cover both command dialects the reader will meet at work |")
    a("| Security lab distribution | Kali Linux, isolated lab only | Standard toolkit, but the wrong daily driver and never a recommended server |")
    a("| Shell | bash for teaching, POSIX sh where portability matters, zsh described rather than taught in depth | bash is the default on nearly every system the reader will touch |")
    a("| Lab platform | Virtual machines for boot, disks, networking and systemd; containers for command and text labs; WSL as an optional quick path | Containers cannot honestly teach boot, storage or kernel behaviour |")
    a("| Verification | Every command is run in the lab; outputs are captured, never invented | A teaching repository is only as good as its honesty |")
    a("| Captures | Terminal recordings generated by committed scripts | A capture that cannot be regenerated becomes wrong within a year |")
    a("| Diagrams | Mermaid inline, original SVG for banner and roadmap | Renders on GitHub in both themes, diffs cleanly, no licence risk |")
    a("| Numbering | Two-digit module and lesson numbers, lowercase hyphenated names | Stable links and predictable ordering |")
    a("| Content licence | Text CC BY-SA 4.0, code MIT | Readers may reuse teaching material with attribution; scripts stay easy to copy |")
    a("")
    a("## 4. How a module works")
    a("")
    a("Each module folder contains a `README.md` (objectives, prerequisites, lesson list, time needed), numbered lesson files, a `labs/` folder, and four assessment files: `exercises.md`, `solutions.md`, `quiz.md` and `cheatsheet.md`. Every lesson follows the seventeen-part template in `MAINTAINERS/STYLE-GUIDE.md`, which implements section 6 of the brief exactly.")
    a("")
    a("A lesson never introduces two new ideas in one command. A lesson may only use commands taught earlier in the same module or in an earlier module.")
    a("")
    a("## 5. Certification alignment")
    a("")
    a("Exam facts were checked on official sites on 12 December 2026 and are recorded in `MAINTAINERS/SOURCE-LOG.md`. Anything not confirmed on an official page is omitted here and tracked in `MAINTAINERS/OPEN-ISSUES.md` rather than guessed.")
    a("")
    a("| Certification | Exam code | Current basis | What it emphasises | Modules that carry the weight |")
    a("|---|---|---|---|---|")
    a("| CompTIA Linux+ | XK0-006 (V8, launched 15 July 2025) | Vendor neutral, distribution agnostic | System management, security, scripting and automation, troubleshooting | 02-07, 11-13, 16 |")
    a("| LPIC-1 | 101-500 and 102-500, objectives v5.0 | Vendor neutral, both families | System architecture, packages, GNU commands, filesystems, shells, admin tasks, networking, security | 02-09, 11-13 |")
    a("| RHCSA | EX200 | Red Hat Enterprise Linux 10 | Ten objective groups: tools, software including Flatpak, shell scripts, running systems, local storage, file systems, deploy and maintain, networking, users and groups, security | 02-13, 16 |")
    a("| LFCS | LFCS, performance based, 2 hours, valid 2 years | Distribution agnostic, Ubuntu or RHEL track | Operations and deployment 25%, networking 25%, storage 20%, essential commands 20%, users and groups 10% | 06-10, 12-14 |")
    a("")
    a("## 6. Module map")
    a("")
    a("| Module | Title | Lessons | Labs | Estimated guided hours |")
    a("|---|---|---|---|---|")
    for m in mods:
        a(f"| {m['n']} | [{m['title']}]({m['folder']}/README.md) | {len(m['lessons'])} | {len(m['labs'])} | {m['hours']} |")
    a(f"| | **Total** | **{tl}** | **{tb}** | **{th}** |")
    a("")
    a("The hours column is a planning estimate: roughly one hour per lesson and forty-five minutes per lab for an average reader. Projects add three to six hours each and are scheduled separately, so the 24-week plan runs at about ten hours a week and the 12-week intensive at about twenty-two.")
    a("")
    a("## 7. Modules in detail")
    a("")
    for m in mods:
        a(f"### {m['n']} {m['title']}")
        a("")
        a(f"Folder: `{m['folder']}/`")
        a("")
        a(m["purpose"])
        a("")
        a(f"Prerequisites: {m['prereq']}. {m['projects']}")
        a("")
        a("| # | Lesson | Topics |")
        a("|---|---|---|")
        for i, (slug, title, topics) in enumerate(m["lessons"], 1):
            a(f"| {i:02d} | {title} | {'; '.join(topics)} |")
        a("")
        a("Labs:")
        a("")
        for slug, title in m["labs"]:
            path = f"{m['folder']}/labs/{slug}.md"
            mark = f"[{title}]({path})" if exists(path) else f"{title} (`{path}`)"
            a(f"- {mark}")
        a("")
        a("Assessment: `exercises.md`, `solutions.md`, `quiz.md`, `cheatsheet.md` in the module folder.")
        a("")
    a("## 8. Projects")
    a("")
    a("Twelve projects of rising difficulty. Each has its own folder with a brief, acceptance criteria, hints, a verification script where one is possible, and a written review.")
    a("")
    for i, (folder, title, desc) in enumerate(data["projects"], 1):
        a(f"{i}. **{title}** (`projects/{folder}/`). {desc}")
    a("")
    a("## 9. Schedules and role paths")
    a("")
    for f, t in [("24-week-plan", "One chapter a week at about ten hours, with review and checkpoint weeks"),
                 ("12-week-intensive", "The same material at about twenty-two hours a week for career changers"),
                 ("checkpoints", "What to be able to do at the end of each week, and how to test it yourself")]:
        a(f"- `schedule/{f}.md`: {t}")
    a("")
    a("Role paths narrow the curriculum without skipping foundations:")
    a("")
    for f, t in ROLES:
        a(f"- `schedule/role-paths/{f}.md`: {t}")
    a("")
    a("## 10. Cheat sheets, reference and resources")
    a("")
    a("Cheat sheets are one page each, printable, and strictly derivable from the lessons; they never contain a command the course has not taught.")
    a("")
    for f, t in CHEATSHEETS:
        a(f"- `cheatsheets/{f}.md`: {t}")
    a("")
    a("Reference files answer a question without teaching:")
    a("")
    for f, t in REFERENCE:
        a(f"- `reference/{f}.md`: {t}")
    a("")
    a("Resources are curated, not dumped. Every link is opened before it is added and carries a checked date.")
    a("")
    for f, t in RESOURCES:
        a(f"- `resources/{f}.md`: {t}")
    a("")
    a("## 11. Additions beyond the brief")
    a("")
    a("These were added because the brief's module list, read literally, leaves gaps that a working administrator hits in the first month:")
    a("")
    a("- Text encoding, locale and time zone (01.11). Encoding bugs and time-zone confusion cause real incidents and are absent from the brief.")
    a("- Building deb and rpm packages (07.07). The brief covers building from source but not packaging.")
    a("- Third-party repositories and supply chain (07.09). Repository trust is now a standard attack path.")
    a("- Legal and ethical boundaries (13.01). The brief requires authorisation statements; a dedicated lesson makes the rules usable.")
    a("- Privilege escalation from a defender's view (13.19), expanded into a full lesson with detection for each technique.")
    a("- Observability overview including eBPF (16.11), honest about depth.")
    a("- Secrets management (14.12). Leaked credentials in CI are a common real incident.")
    a("- Documentation and runbooks (15.12). Operations fail on undocumented systems more often than on unfamiliar commands.")
    a("- A 25-scenario broken-system set (16.10), rather than a list, because troubleshooting is learned by repetition.")
    a("")
    a("## 12. Deliberate omissions")
    a("")
    a("Out of scope, with a pointer instead of a pretence:")
    a("")
    a("- Windows Server administration, Active Directory design, macOS and BSD administration.")
    a("- Kernel development, writing device drivers, deep C programming.")
    a("- Kubernetes administration beyond fundamentals; a CKA-level course is a separate body of work.")
    a("- A full mail server with deliverability engineering; the course teaches the concepts and the relay-only design most organisations use.")
    a("- ZFS in depth; Btrfs is covered and ZFS is linked in resources.")
    a("- Vendor-specific storage arrays and hypervisors other than KVM.")
    a("- Certified ethical hacking content. Security lessons are defensive, or offensive only against the reader's own lab, with detection and prevention included.")
    a("")
    a("## 13. Decisions made, and what remains open")
    a("")
    a("Settled on 12 December 2026 when the owner approved Phase 0:")
    a("")
    a("- British English, and the baseline of Ubuntu Server 26.04 LTS, Rocky Linux 10 and Kali in isolation.")
    a("- Text under CC BY-SA 4.0, code under MIT.")
    a("- The repository is public under the `zeiro123` GitHub account; content is reviewed before each module is merged.")
    a("- Terminal captures are generated from committed tape files, not hand-assembled.")
    a("")
    a("Still open:")
    a("")
    a("1. GitHub Actions on a private repository consume metered minutes; the link checker is the expensive workflow.")
    a("2. The certification map omits RHCSA duration and price because they could not be verified automatically.")
    a("3. Whether to add the full CompTIA Linux+ V8 domain weights once the official objectives document has been read.")
    a("")
    a("## 14. Sources checked for this document")
    a("")
    a("| Source | Used for | Checked |")
    a("|---|---|---|")
    a("| comptia.org, Linux+ certification page | Exam code XK0-006, version V8, launch date, format, passing score | 12 Dec 2026 |")
    a("| wiki.lpi.org, LPIC-1 Objectives V5.0 | Objective structure, exam codes 101-500 and 102-500 | 12 Dec 2026 |")
    a("| redhat.com, EX200 exam page | Ten objective groups, RHEL 10 basis | 12 Dec 2026 |")
    a("| training.linuxfoundation.org, LFCS page | Domain weights, 2 hour duration, 2 year validity | 12 Dec 2026 |")
    a("| documentation.ubuntu.com and ubuntu.com blog | Ubuntu 26.04 LTS release date, 23 April 2026 | 12 Dec 2026 |")
    a("| rockylinux.org and release notes | Rocky Linux 10.3 current release line | 12 Dec 2026 |")
    a("| dl.k8s.io/release/stable.txt | Kubernetes stable version v1.37.4 | 12 Dec 2026 |")
    a("")
    with open(OUT, "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(L).rstrip("\n") + "\n")
    print(f"wrote {OUT}: {len(L)} lines, {tl} lessons, {tb} labs, {th} hours")


if __name__ == "__main__":
    build()
