#!/usr/bin/env bash
# Look for credential-shaped strings. This is a tripwire, not a scanner.
set -euo pipefail
python3 - <<'PY'
import os
import re
import sys

PATTERNS = [
    ('aws access key', re.compile(r'AKIA[0-9A-Z]{16}')),
    ('private key block', re.compile(r'-----BEGIN (RSA |EC |OPENSSH |DSA |PGP )?PRIVATE KEY-----')),
    ('github token', re.compile(r'gh[pousr]_[A-Za-z0-9]{30,}')),
    ('slack token', re.compile(r'xox[abprs]-[A-Za-z0-9-]{10,}')),
    ('google api key', re.compile(r'AIza[0-9A-Za-z_-]{35}')),
    ('password assignment', re.compile(r'(?i)\b(password|passwd|secret|api[_-]?key|token)\s*[:=]\s*["\']?[^\s"\']{8,}')),
]
# Command output and field layouts are not credentials: 'passwd: password changed',
# 'passwd: Authentication token ...' and 'name:password:GID:members' are documented
# text, so they are allowed explicitly rather than weakening the pattern.
ALLOW = re.compile(r'(?i)(example|sample|placeholder|your-|<|\$|xxxx|changeme|hunter2|correct-horse|password changed|authentication token|gid:members|name:password)')
SKIP_DIRS = {'.git', '.build', 'node_modules'}
SKIP_FILES = {'scripts/check-secrets.sh'}

hits = []
for root, dirs, names in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for name in names:
        path = os.path.normpath(os.path.join(root, name))
        if path.replace('\\', '/') in SKIP_FILES:
            continue
        if not name.endswith(('.md', '.sh', '.py', '.yml', '.yaml', '.conf', '.env', '.json', '.toml')):
            continue
        try:
            lines = open(path, encoding='utf-8').read().splitlines()
        except (OSError, UnicodeDecodeError):
            continue
        for lineno, line in enumerate(lines, 1):
            for label, pattern in PATTERNS:
                if pattern.search(line) and not ALLOW.search(line):
                    hits.append(f'{path}:{lineno}: {label}')
for h in hits:
    print('FAIL secret ' + h, file=sys.stderr)
print(f'{len(hits)} possible secret(s) found')
sys.exit(1 if hits else 0)
PY
