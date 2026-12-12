# Terminal captures

Captures are generated from recorded sessions, never assembled by hand.

- Source tape: `scripts/captures/<module-folder>.tape`
- Output: `assets/captures/<module-folder>/<lesson>-<name>.gif`

Regenerate with:

```bash
vhs scripts/captures/01-linux-foundations.tape
```

VHS runs on Linux and macOS, and in a container on Windows. The tape files are committed so a capture can always be re-recorded against the current version of a command.

A capture supplements the text, it never replaces it: every command and its output also appear in the lesson as copyable text.
