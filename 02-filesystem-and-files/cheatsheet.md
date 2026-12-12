# Module 02 cheat sheet

One page for revision. Every command here is taught in module 02.

## Layout

```bash
ls -F /                     # top level with type markers
ls -l /bin /sbin /lib       # prove the /usr merge
man 7 file-hierarchy        # the distribution's own statement
findmnt -n -o TARGET,FSTYPE # what is a real filesystem
```

## Paths and listing

```bash
pwd; pwd -P                 # logical and physical
cd /var/log; cd ..; cd -    # absolute, parent, previous
ls -l                       # mode, links, owner, group, size, time
ls -la                      # include . and ..
ls -lt / ls -ltr            # newest first / oldest first
ls -lS                      # largest first
ls -d */                    # directories themselves
ls -li                      # inode numbers
ls -lh                      # human-readable sizes
```

## Create, copy, move, delete

```bash
mkdir -p a/b/c              # parents, idempotent
touch -t 202601010900 f     # set mtime
touch -d '2026-06-01 12:00' f
cp -a src dst               # archive: recurse, preserve, keep links
cp -p src dst               # preserve mode and times only
mv a b                      # rename in place, copy across filesystems
rm -ri dir                  # recursive, ask
rmdir dir                   # only if empty
rm -- -dashfile             # end of options
```

## Inspect

```bash
file name                   # content type, ignores extension
stat name                   # full metadata, four timestamps
stat -c '%n %s %a %U:%G' *  # script-friendly
tree -L 2                   # if installed
find . -maxdepth 2 | sort   # always available
```

## Names, links and inodes

```bash
ln file link                # hard link
ln -s target link           # symbolic link
readlink link               # stored path
readlink -f link            # resolved absolute path
stat -c '%i %h' file        # inode and link count
find . -samefile file       # every name for the inode
find . -xtype l             # broken symlinks
df -i                       # inode usage
lsof +L1                    # deleted but open
```

## Patterns

```bash
echo {a,b}{1,2}             # a1 a2 b1 b2
echo {01..05}               # 01 02 03 04 05
echo img{0001..0003}.png
ls *.txt                    # glob
ls report?.txt              # exactly one character
ls [di]*                    # first character in set
shopt -s failglob           # unmatched glob is an error
printf '%s\n' PATTERN | wc -l   # count matches first
```

## Search

```bash
find . -name '*.txt'
find . -type f -size +1M
find . -newermt '2026-12-01'
find . -mmin -60
find . -perm -4000 -type f
find . -links +1
find . -maxdepth 2 -xdev
find . -name '*.tmp' -exec rm -v {} +
locate -b pattern           # index-based, may be stale
```

## Which command runs

```bash
type ls / type -a ls        # all layers
command -v ls               # script-safe
which ls                    # PATH only
whereis ls                  # binary, source, man page
hash -r                     # clear the path cache
```
