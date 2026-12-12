# Module 01 cheat sheet

One page for revision. Every command here is taught in module 01.

## Identify the machine

```bash
cat /etc/os-release              # distribution, version, codename
grep PRETTY_NAME /etc/os-release
uname -r                         # kernel release
uname -m                         # architecture
uname -a                         # everything
cat /proc/version                # kernel build string
cat /proc/cmdline                # boot parameters
systemd-detect-virt              # kvm, wsl, none
```

## Packages and provenance

```bash
dpkg -S /usr/bin/ls              # which package owns a file (Debian)
rpm -qf /usr/bin/ls              # which package owns a file (RHEL)
dpkg -s bash | grep -i license   # licence from metadata
head -20 /usr/share/doc/bash/copyright
```

## Kernel and distribution

```bash
ls /lib/modules                  # installed module trees
ls /boot                         # kernels, initramfs, config
dpkg -l 'linux-image-*'          # kernel packages (Debian)
rpm -q kernel                    # kernel packages (RHEL)
```

## Shells

```bash
echo "$SHELL"                    # login shell
ps -p $$ -o comm=                # running shell
bash --version | head -1
ls -l /bin/sh                    # sh implementation
type -a echo                     # builtin, alias, binary
cat /etc/shells
```

## Terminals

```bash
tty                              # your terminal device
tty | cat                        # "not a tty"
ps -p 1 -o comm=                 # init system
stty -a | head -2                # interrupt, eof, window size
script -qec 'tty' /dev/null      # allocate a pty
```

## Prompt and quoting

```bash
echo "${PS1:-unset}"
PS1='\u@\h:\w\$ '
printf '%s\n' $var              # splits on spaces
printf '%s\n' "$var"            # one argument
echo {a,b,c}                     # brace expansion
echo -- -dashfile                # end of options
```

## Help

```bash
man ls                           # section 1: command
man 5 passwd                     # section 5: file format
man 2 fork                       # section 2: system call
man -w ls                        # which page file
man -k "copy files"              # same as apropos
apropos "disk usage"
whatis cp
info coreutils
help echo                        # shell builtin only
```

## Completion and history

```bash
bind -l | wc -l                  # readline functions
bind -P | grep history
history | tail -20
history -w                       # write history now
shopt -s histappend
HISTCONTROL=ignoreboth
```

Keys: Tab completes, Tab Tab lists, Ctrl-R searches history, Ctrl-C interrupts, Ctrl-D ends input, Ctrl-L clears the screen, Ctrl-A and Ctrl-E move to line start and end.

## Locale and time

```bash
locale                           # all categories
locale charmap                   # encoding
locale -a                        # installed locales
localectl status
timedatectl                      # local, UTC, zone
TZ=UTC date                      # one command in another zone
date -u
```
