---
title: Text encoding, locale and time zone
module: 01
lesson: 11
difficulty: beginner
time: 30 minutes
prerequisites: [01-10]
---

# Text encoding, locale and time zone

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 30 minutes |
| Prerequisites | Lesson 01.10 |

## What you will be able to do

- Explain what a character encoding is and why UTF-8 replaced the older set.
- Read `locale` output and say which setting affects which behaviour.
- Diagnose the three most common locale faults: wrong sorting, mojibake and a script that fails on non-ASCII input.
- Set and verify the system time zone, and explain why servers run in UTC.

## Why it matters

A CSV import fails on one machine and works on another because the locale decides what a comma and a decimal point mean. A log file shows `Ã©` instead of `é` because something read UTF-8 as Latin-1. A backup runs twice at the wrong hour because the time zone changed under it.

These faults look like application bugs and are almost always environment bugs. An administrator who reads `locale` and `timedatectl` first resolves them in minutes.

## In plain language

A character encoding is a code book: it maps characters to numbers. If two programs use different code books, the same bytes spell different words.

A locale is a bundle of conventions: language, how numbers and dates are written, how text is sorted, and which code book is assumed. Time zone is separate again, and it decides what "02:00" means.

## Technically

**ASCII** defined 128 characters: English letters, digits, punctuation and control codes. It could not represent most of the world's writing, so dozens of incompatible extensions appeared, each using the upper 128 values differently. The result was text that could be read only if you knew which extension produced it.

**UTF-8** encodes all of Unicode using one to four bytes per character, and its first 128 values are identical to ASCII. That compatibility is why it won: existing English text did not change, and everything else gained a representation.

A **locale** is named `language_COUNTRY.encoding`, for example `en_GB.UTF-8` or `de_DE.UTF-8`. It sets several categories independently:

| Category | Controls |
|---|---|
| `LC_CTYPE` | Character classification: what counts as a letter, upper/lower case, multibyte handling |
| `LC_COLLATE` | Sorting order |
| `LC_NUMERIC` | Decimal separator and thousands grouping |
| `LC_TIME` | Date and time formats |
| `LC_MONETARY` | Currency formatting |
| `LC_MESSAGES` | Language of program messages |
| `LANG` | Default for all categories not set explicitly |
| `LC_ALL` | Overrides everything; use only for a single command |

Time zone is independent of locale. The kernel keeps time in UTC; the system's zone decides how it is displayed and how scheduled jobs that specify local time behave.

## Diagram

```mermaid
flowchart LR
    B[Bytes in a file] --> E{Which encoding?}
    E -->|UTF-8| U[Unicode characters]
    E -->|Latin-1| L[Different characters]
    U --> T[Text you can read]
    L --> M[Mojibake]
    C[Clock in UTC] --> Z[Time zone setting]
    Z --> D[Displayed local time]
```

Bytes are not text until an encoding is agreed, and a timestamp is not a local time until a zone is agreed.

## Commands

### locale

Purpose: show the current locale settings, category by category.

```bash
locale
```

Output from the lab system, first lines:

```text
LANG=C.UTF-8
LANGUAGE=
LC_CTYPE="C.UTF-8"
LC_NUMERIC="C.UTF-8"
```

Line by line: `LANG` is the default for every category. `LANGUAGE` is a GNU extension used for message translation priority. `LC_CTYPE` decides character handling, which is why it appears first among the categories. `C.UTF-8` means the C locale's conventions with UTF-8 encoding: predictable output, no translated messages, but correct multibyte handling. Servers often use it deliberately for exactly that reason.

### locale charmap

Purpose: state the encoding the current locale expects.

```bash
locale charmap
```

```text
UTF-8
```

Under `LC_ALL=C` the same command reports:

```text
ANSI_X3.4-1968
```

Line by line: that is the official name for ASCII. Running a program under `LC_ALL=C` tells it to expect ASCII, which is why non-ASCII input can fail or be mangled: the program is not wrong, it was told the wrong encoding.

### locale -a

Purpose: list the locales installed on the system.

```bash
locale -a | head -3
```

```text
C
C.utf8
POSIX
```

Line by line: `C` and `POSIX` are the same minimal locale; `C.utf8` is the UTF-8 variant. A system with only these three has no `en_GB.UTF-8` or `de_DE.UTF-8`, which is common on minimal images: generating locales is a separate step (`locale-gen` on Debian family, `localedef` directly elsewhere).

### localectl

Purpose: show and set the system locale and keyboard mapping, on systemd systems.

```bash
localectl status
```

```text
System Locale: LANG=C.UTF-8
    VC Keymap: (unset)
   X11 Layout: us
    X11 Model: pc105
```

Line by line: the system locale, the virtual console keymap (unset here), and the graphical layout. `localectl set-locale LANG=en_GB.UTF-8` changes it persistently; the new value applies to new sessions.

### timedatectl

Purpose: show time, time zone and synchronisation state.

```bash
timedatectl
```

```text
               Local time: Sat 2026-12-12 20:03:07 CAT
           Universal time: Sat 2026-12-12 18:03:07 UTC
                 RTC time: Sat 2026-12-12 18:03:07
                Time zone: Africa/Harare (CAT, +0200)
```

Line by line: local time in the configured zone, the same instant in UTC, the hardware clock, and the zone with its abbreviation and offset. The two-hour difference here is the zone offset, not drift. `timedatectl list-timezones` lists valid names; `timedatectl set-timezone UTC` is the usual choice for a server.

## Files and configuration

| Path | Purpose |
|---|---|
| `/etc/locale.conf` | System locale, read at boot on systemd systems |
| `/etc/default/locale` | Debian-family locale file |
| `/etc/localtime` | Symlink or copy of the zone file in use |
| `/usr/share/zoneinfo/` | The zone database |
| `/etc/timezone` | Debian-family zone name |
| `/etc/locale.gen` | Which locales to generate on Debian family |

| Variable | Set where | Effect |
|---|---|---|
| `LANG` | `/etc/locale.conf`, `~/.bashrc` | Default for all categories |
| `LC_ALL` | Per command | Overrides everything; temporary |
| `LC_CTYPE` | As above | Character handling |
| `LC_COLLATE` | As above | Sort order |
| `TZ` | Per command or `/etc/localtime` | Time zone for one process |

## Guided walkthrough

1. Read your locale, category by category.

   ```bash
   locale
   ```

2. Ask which encoding it implies.

   ```bash
   locale charmap
   ```

3. See what happens under the minimal locale.

   ```bash
   LC_ALL=C locale charmap
   LC_ALL=C locale | head -3
   ```

4. Sort the same list under two locales and compare the order.

   ```bash
   printf '%s\n' b a B A | LC_ALL=C sort
   printf '%s\n' b a B A | LC_ALL=C.UTF-8 sort
   ```

   The order differs because `LC_COLLATE` differs; this is why sorted output from one machine may not match another.

5. Read the time zone and both clocks.

   ```bash
   timedatectl
   date -u
   date
   ```

6. Set a time zone for one command only, without changing the system.

   ```bash
   TZ=UTC date
   TZ=America/New_York date
   ```

## Common mistakes

### `Character set not supported` or mojibake

Cause: the program read UTF-8 bytes as Latin-1, or was told ASCII by `LC_ALL=C`.

Fix: check `locale charmap`; set `LANG` and `LC_ALL` to a UTF-8 locale for the program. Convert files with `iconv` rather than guessing.

### Sorting differs between servers

Cause: `LC_COLLATE` differs, often because one server has `en_US.UTF-8` and the other `C.UTF-8`.

Fix: set the locale explicitly in the script, or sort with a defined collation for reproducible output.

### A comma decimal separator breaks a CSV import

Cause: `LC_NUMERIC` is set to a locale that writes `1,5`.

Fix: run the tool under `LC_ALL=C` (or `LC_NUMERIC=C`) when the format is machine-readable.

### Scheduled jobs run at the wrong hour after a zone change

Cause: jobs scheduled in local time while the zone changed, or one host in a different zone.

Fix: run servers in UTC and schedule in UTC, then convert for humans at the presentation layer.

## Security notes

- Time correctness underpins TLS certificate validation, Kerberos, logs and audit trails. A wrong clock breaks security silently; module 12 covers time synchronisation.
- `LC_ALL` inherited from an untrusted environment can change how a privileged program parses input. Set it explicitly in services.
- Locale files and zone data are package-managed; a tampered `zoneinfo` changes what your logs claim happened.
- Logs should record UTC, with the zone stated; mixing local times from several hosts makes incident timelines unreliable.

## Who uses this

- System administrators: set servers to UTC and a UTF-8 locale, then verify.
- DevOps engineers: reproducible builds and pipelines depend on a fixed locale.
- Network engineers: device clocks and log timestamps must agree with servers.
- Security practitioners: timeline analysis depends on consistent, correct time.
- Support staff: "what does the screen show" is often a locale question, not a bug.

## Debian and RHEL differences

| Task | Debian family | RHEL family |
|---|---|---|
| List installed locales | `locale -a` | `locale -a` |
| Generate a locale | `sudo locale-gen en_GB.UTF-8` after editing `/etc/locale.gen` | `sudo localedef -i en_GB -f UTF-8 en_GB.UTF-8` |
| Set system locale | `localectl set-locale` or `/etc/default/locale` | `localectl set-locale` |
| Time zone file | `/etc/timezone` and `/etc/localtime` | `/etc/localtime` |
| Set time zone | `sudo timedatectl set-timezone UTC` | `sudo timedatectl set-timezone UTC` |

## Exercises

**Beginner.** Record `locale`, `locale charmap` and `timedatectl` output on your lab machine, and state whether the locale is UTF-8.

**Intermediate.** Sort the same ten-line list under `C` and under your default locale, and explain the difference in one paragraph.

**Challenge.** A log file contains `Ã©` where `é` was expected. Write the three commands you would use to confirm the encoding, convert the file if appropriate, and prove the result, without modifying the original.

## Knowledge check

1. Why did UTF-8 replace the ASCII extensions?
2. Which locale category controls sorting, and which controls decimal separators?
3. What does `LC_ALL` override, and why is it dangerous to set globally?
4. Why do servers usually run in UTC?
5. What does `locale charmap` report, and what does `ANSI_X3.4-1968` mean?

## Summary and further reading

Bytes are not text until an encoding is agreed; a timestamp is not a local time until a zone is agreed. Set servers to a UTF-8 locale and UTC, set `LC_ALL` only per command, and check `locale` and `timedatectl` before blaming an application.

- Unicode and UTF-8: <https://home.unicode.org/>
- IANA time zone database: <https://www.iana.org/time-zones>
- glibc locale documentation: <https://www.gnu.org/software/libc/manual/html_node/Locales.html>

## Navigation

Previous: [Tab completion, history and shortcuts](10-tab-completion-history-shortcuts.md)
Next: [Module 02: Filesystem and files](../02-filesystem-and-files/README.md)
Module: [Module 01 overview](README.md)
