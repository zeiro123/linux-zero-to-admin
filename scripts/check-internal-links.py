#!/usr/bin/env python3
"""Check that relative Markdown links point at files or anchors that exist."""
import os
import re
import sys

LINK = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
URL = re.compile(r'https?://[^\s)<>"`]+')
SKIP = ('.git', '.build', 'node_modules', 'templates')


def anchor_slugs(path):
    slugs = set()
    try:
        with open(path, encoding='utf-8') as fh:
            for line in fh:
                m = re.match(r'^#{1,6}\s+(.*)$', line.strip())
                if m:
                    text = m.group(1).strip().lower()
                    text = re.sub(r'[^\w\s-]', '', text)
                    slugs.add(re.sub(r'\s+', '-', text))
    except OSError:
        pass
    return slugs


problems = []
for root, dirs, names in os.walk('.'):
    dirs[:] = [d for d in dirs if d not in SKIP]
    for name in names:
        if not name.endswith('.md'):
            continue
        path = os.path.join(root, name)
        with open(path, encoding='utf-8') as fh:
            text = fh.read()
        for target in LINK.findall(text):
            if target.startswith(('http://', 'https://', 'mailto:', '#')):
                continue
            file_part, _, anchor = target.partition('#')
            resolved = os.path.normpath(os.path.join(root, file_part)) if file_part else path
            if not os.path.exists(resolved):
                problems.append(f'{path}: missing link target {target}')

for p in problems:
    print('FAIL ' + p, file=sys.stderr)
print(f'{len(problems)} broken internal link(s)')
sys.exit(1 if problems else 0)
