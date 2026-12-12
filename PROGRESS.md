# Progress

This file is the task list for the whole repository. Work top to bottom; the first unchecked item is where the next session starts.

## How to resume

1. Read `CURRICULUM.md` for what the item is supposed to contain.
2. Read this file and find the first unchecked box.
3. Work on that item only, in the branch named for its module.
4. Tick the box in the same commit as the work it describes. A box is ticked only when the file exists, follows the template, and its commands have been run.
5. Report what was finished, what remains and what is blocked. Never tick a box for work that is partially done.

## Status

| Phase | State |
|---|---|
| 0 Plan | Complete, approved 12 December 2026 |
| 1 Skeleton | Complete |
| 2 Pilot module 01 | Written, awaiting style approval |
| 3 Content, 217 lessons across 17 modules | Modules 00, 01 and 02 complete: 33 of 217 lessons |
| 4 Extras | Not started |
| 5 Verification | Not started |

## Phase 0: plan

- [x] `CURRICULUM.md`
- [x] `PROGRESS.md`
- [x] `MAINTAINERS/SOURCE-LOG.md`
- [x] Research current sources for exam codes, distribution versions and tool versions
- [x] Create private repository `linux-zero-to-admin`
- [x] Initial commit with the three Phase 0 files
- [x] Owner approval of `CURRICULUM.md` and this file

## Phase 1: skeleton

Root files:

- [x] `README.md`
- [x] `CONTRIBUTING.md`
- [x] `ATTRIBUTIONS.md`
- [x] `LICENSE`
- [x] `LICENSE-CODE`
- [x] `CODE_OF_CONDUCT.md`
- [x] `SECURITY.md`
- [x] `.gitignore`
- [x] `.markdownlint.json`
- [x] `.lychee.toml`
- [x] `.editorconfig`

Maintainer documents:

- [x] `MAINTAINERS/STYLE-GUIDE.md`
- [x] `MAINTAINERS/DECISIONS.md`
- [x] `MAINTAINERS/OPEN-ISSUES.md`
- [x] `MAINTAINERS/MISSING-SCREENSHOTS.md`
- [x] `MAINTAINERS/COVERAGE.md`

Templates:

- [x] `templates/LESSON-TEMPLATE.md`
- [x] `templates/MODULE-README-TEMPLATE.md`
- [x] `templates/LAB-TEMPLATE.md`
- [x] `templates/PROJECT-TEMPLATE.md`
- [x] `templates/QUIZ-TEMPLATE.md`

Validation scripts:

- [x] `scripts/check-structure.sh`
- [x] `scripts/check-lessons.sh`
- [x] `scripts/check-no-emoji.sh`
- [x] `scripts/check-secrets.sh`
- [x] `scripts/check-placeholders.sh`
- [x] `scripts/check-links.sh`
- [x] `scripts/check-mermaid.sh`
- [x] `scripts/lint.sh`

Additional tooling added during Phase 1:

- [x] `scripts/check-internal-links.py`
- [x] `scripts/build-curriculum.py`
- [x] `scripts/extract-mermaid.py`
- [x] `scripts/puppeteer.json`
- [x] `scripts/lab-reset.sh`
- [x] `tools/curriculum-data.json`

GitHub Actions:

- [x] `.github/workflows/structure.yml`
- [x] `.github/workflows/markdown.yml`
- [x] `.github/workflows/links.yml`
- [x] `.github/workflows/shellcheck.yml`
- [x] `.github/workflows/mermaid.yml`
- [x] `.github/workflows/no-emoji.yml`
- [x] `.github/workflows/secrets.yml`
- [x] `.github/workflows/placeholders.yml`
- [x] `.github/PULL_REQUEST_TEMPLATE.md`
- [x] `.github/ISSUE_TEMPLATE/bug.md`
- [x] `.github/ISSUE_TEMPLATE/content-request.md`

Lab environment:

- [x] `labs-environment/README.md`
- [x] `labs-environment/compose.yaml`
- [x] `labs-environment/images/Dockerfile.debian`
- [x] `labs-environment/images/Dockerfile.rhel`
- [x] `labs-environment/vm/VIRTUALBOX.md`
- [x] `labs-environment/vm/KVM.md`
- [x] `labs-environment/vm/CLOUD.md`

Assets:

- [x] `assets/banner.svg`
- [x] `assets/roadmap.svg`
- [x] `assets/diagrams/README.md`
- [x] `assets/captures/README.md`
- [x] `assets/images/README.md`

Module folders and READMEs (one branch, one pull request each, from Phase 3 onwards):

- [x] `00-getting-started/README.md`
- [x] `01-linux-foundations/README.md`
- [x] `02-filesystem-and-files/README.md`
- [ ] `03-text-and-streams/README.md`
- [ ] `04-users-and-groups/README.md`
- [ ] `05-permissions/README.md`
- [ ] `06-processes-and-boot/README.md`
- [ ] `07-packages-and-software/README.md`
- [ ] `08-storage/README.md`
- [ ] `09-networking/README.md`
- [ ] `10-remote-access/README.md`
- [ ] `11-shell-scripting/README.md`
- [ ] `12-servers-and-services/README.md`
- [ ] `13-security/README.md`
- [ ] `14-devops/README.md`
- [ ] `15-datacenter-and-operations/README.md`
- [ ] `16-performance-and-troubleshooting/README.md`

Empty folders created with `.gitkeep`: `projects/`, `schedule/`, `schedule/role-paths/`, `cheatsheets/`, `reference/`, `resources/`.

## Phase 2: pilot, module 01

Write module 01 completely, in the style proposed in `MAINTAINERS/STYLE-GUIDE.md`, then stop for owner approval of the style.

- [x] `01-linux-foundations/README.md`
- [x] `01-linux-foundations/01-what-an-operating-system-does.md`
- [x] `01-linux-foundations/02-unix-gnu-and-linux-history.md`
- [x] `01-linux-foundations/03-kernel-versus-distribution.md`
- [x] `01-linux-foundations/04-distribution-families-and-release-models.md`
- [x] `01-linux-foundations/05-open-source-licences.md`
- [x] `01-linux-foundations/06-terminal-console-tty-and-shell.md`
- [x] `01-linux-foundations/07-bash-zsh-and-sh.md`
- [x] `01-linux-foundations/08-the-prompt-and-command-syntax.md`
- [x] `01-linux-foundations/09-getting-help-man-info-apropos.md`
- [x] `01-linux-foundations/10-tab-completion-history-shortcuts.md`
- [x] `01-linux-foundations/11-text-encoding-and-locale.md`
- [x] `01-linux-foundations/labs/lab-01-identify-your-system.md`
- [x] `01-linux-foundations/labs/lab-02-shell-exploration.md`
- [x] `01-linux-foundations/labs/lab-03-man-page-workout.md`
- [x] `01-linux-foundations/exercises.md`
- [x] `01-linux-foundations/solutions.md`
- [x] `01-linux-foundations/quiz.md`
- [x] `01-linux-foundations/cheatsheet.md`
- [ ] `scripts/captures/01-linux-foundations.tape` and the captures it produces under `assets/captures/01-linux-foundations/`
- [ ] All module 01 commands run in the lab; outputs pasted from the session, not typed from memory
- [ ] Owner approval of the style (module 01 pull request)

## Phase 3: content, module by module

Order: 00, then 02 to 16. Module 01 is finished in Phase 2. For each module: create the branch, write every file, run every command, record the captures, run `scripts/lint.sh`, open one pull request, and merge only when the checks pass and the owner has seen the module.

### Module 00 Getting started (10 lessons, 3 labs)

- [ ] `00-getting-started/README.md`
- [x] `00-getting-started/01-how-to-use-this-repository.md`
- [x] `00-getting-started/02-what-a-lab-is-and-why-you-need-one.md`
- [x] `00-getting-started/03-installing-virtualbox.md`
- [x] `00-getting-started/04-installing-ubuntu-server.md`
- [x] `00-getting-started/05-installing-rocky-linux.md`
- [x] `00-getting-started/06-installing-kali-linux.md`
- [x] `00-getting-started/07-wsl-as-a-quick-lab.md`
- [x] `00-getting-started/08-containers-as-a-lab.md`
- [x] `00-getting-started/09-cloud-instances-and-cost-safety.md`
- [x] `00-getting-started/10-snapshots-clones-and-lab-recovery.md`
- [x] `00-getting-started/labs/lab-01-install-your-first-vm.md`
- [x] `00-getting-started/labs/lab-02-build-the-distribution-pair.md`
- [x] `00-getting-started/labs/lab-03-snapshot-and-rollback-drill.md`
- [x] `00-getting-started/exercises.md`
- [x] `00-getting-started/solutions.md`
- [x] `00-getting-started/quiz.md`
- [x] `00-getting-started/cheatsheet.md`
- [ ] `scripts/captures/00-getting-started.tape` and captures under `assets/captures/00-getting-started/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 00 opened and reviewed

### Module 02 Filesystem and files (12 lessons, 4 labs)

- [x] `02-filesystem-and-files/README.md`
- [x] `02-filesystem-and-files/01-the-filesystem-hierarchy-standard.md`
- [x] `02-filesystem-and-files/02-top-level-directories-tour.md`
- [x] `02-filesystem-and-files/03-absolute-and-relative-paths.md`
- [x] `02-filesystem-and-files/04-ls-cd-pwd.md`
- [x] `02-filesystem-and-files/05-mkdir-touch-cp-mv-rm.md`
- [x] `02-filesystem-and-files/06-file-stat-and-tree.md`
- [x] `02-filesystem-and-files/07-wildcards-and-brace-expansion.md`
- [x] `02-filesystem-and-files/08-hard-links.md`
- [x] `02-filesystem-and-files/09-symbolic-links.md`
- [x] `02-filesystem-and-files/10-inodes-and-how-files-are-stored.md`
- [x] `02-filesystem-and-files/11-find-and-locate.md`
- [x] `02-filesystem-and-files/12-which-whereis-and-type.md`
- [x] `02-filesystem-and-files/labs/lab-01-build-a-directory-tree.md`
- [x] `02-filesystem-and-files/labs/lab-02-globbing-drill.md`
- [x] `02-filesystem-and-files/labs/lab-03-links-and-inodes.md`
- [x] `02-filesystem-and-files/labs/lab-04-find-hunt.md`
- [x] `02-filesystem-and-files/exercises.md`
- [x] `02-filesystem-and-files/solutions.md`
- [x] `02-filesystem-and-files/quiz.md`
- [x] `02-filesystem-and-files/cheatsheet.md`
- [ ] `scripts/captures/02-filesystem-and-files.tape` and captures under `assets/captures/02-filesystem-and-files/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 02 opened and reviewed

### Module 03 Text and streams (14 lessons, 4 labs)

- [ ] `03-text-and-streams/README.md`
- [ ] `03-text-and-streams/01-cat-tac-nl-and-less.md`
- [ ] `03-text-and-streams/02-head-tail-and-following-logs.md`
- [ ] `03-text-and-streams/03-echo-printf-and-escaping.md`
- [ ] `03-text-and-streams/04-stdin-stdout-stderr.md`
- [ ] `03-text-and-streams/05-redirection.md`
- [ ] `03-text-and-streams/06-pipes.md`
- [ ] `03-text-and-streams/07-here-documents-and-here-strings.md`
- [ ] `03-text-and-streams/08-tee-and-xargs.md`
- [ ] `03-text-and-streams/09-grep-and-basic-regular-expressions.md`
- [ ] `03-text-and-streams/10-sed-stream-editing.md`
- [ ] `03-text-and-streams/11-awk-field-processing.md`
- [ ] `03-text-and-streams/12-cut-sort-uniq-tr-wc-diff.md`
- [ ] `03-text-and-streams/13-nano.md`
- [ ] `03-text-and-streams/14-vim.md`
- [ ] `03-text-and-streams/labs/lab-01-log-triage.md`
- [ ] `03-text-and-streams/labs/lab-02-text-report.md`
- [ ] `03-text-and-streams/labs/lab-03-sed-awk-rewrite.md`
- [ ] `03-text-and-streams/labs/lab-04-vim-rescue.md`
- [ ] `03-text-and-streams/exercises.md`
- [ ] `03-text-and-streams/solutions.md`
- [ ] `03-text-and-streams/quiz.md`
- [ ] `03-text-and-streams/cheatsheet.md`
- [ ] `scripts/captures/03-text-and-streams.tape` and captures under `assets/captures/03-text-and-streams/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 03 opened and reviewed

### Module 04 Users and groups (11 lessons, 3 labs)

- [ ] `04-users-and-groups/README.md`
- [ ] `04-users-and-groups/01-uid-gid-and-the-identity-model.md`
- [ ] `04-users-and-groups/02-etc-passwd-field-by-field.md`
- [ ] `04-users-and-groups/03-etc-shadow-and-password-hashing.md`
- [ ] `04-users-and-groups/04-etc-group-and-etc-gshadow.md`
- [ ] `04-users-and-groups/05-etc-skel-login-defs-and-defaults.md`
- [ ] `04-users-and-groups/06-useradd-usermod-userdel-versus-adduser.md`
- [ ] `04-users-and-groups/07-passwd-chage-and-password-ageing.md`
- [ ] `04-users-and-groups/08-sudo-and-sudoers.md`
- [ ] `04-users-and-groups/09-su-and-switching-identities.md`
- [ ] `04-users-and-groups/10-pam-architecture.md`
- [ ] `04-users-and-groups/11-account-auditing-and-last-logon.md`
- [ ] `04-users-and-groups/labs/lab-01-onboard-a-user.md`
- [ ] `04-users-and-groups/labs/lab-02-delegate-with-sudo.md`
- [ ] `04-users-and-groups/labs/lab-03-audit-the-accounts.md`
- [ ] `04-users-and-groups/exercises.md`
- [ ] `04-users-and-groups/solutions.md`
- [ ] `04-users-and-groups/quiz.md`
- [ ] `04-users-and-groups/cheatsheet.md`
- [ ] `scripts/captures/04-users-and-groups.tape` and captures under `assets/captures/04-users-and-groups/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 04 opened and reviewed

### Module 05 Permissions (10 lessons, 3 labs)

- [ ] `05-permissions/README.md`
- [ ] `05-permissions/01-rwx-on-files.md`
- [ ] `05-permissions/02-rwx-on-directories.md`
- [ ] `05-permissions/03-symbolic-and-numeric-modes.md`
- [ ] `05-permissions/04-chmod-chown-chgrp.md`
- [ ] `05-permissions/05-umask-and-default-permissions.md`
- [ ] `05-permissions/06-suid.md`
- [ ] `05-permissions/07-sgid-and-directory-inheritance.md`
- [ ] `05-permissions/08-sticky-bit-and-shared-directories.md`
- [ ] `05-permissions/09-access-control-lists.md`
- [ ] `05-permissions/10-file-attributes-and-capabilities.md`
- [ ] `05-permissions/labs/lab-01-shared-team-directory.md`
- [ ] `05-permissions/labs/lab-02-break-and-fix-permissions.md`
- [ ] `05-permissions/labs/lab-03-capabilities-in-practice.md`
- [ ] `05-permissions/exercises.md`
- [ ] `05-permissions/solutions.md`
- [ ] `05-permissions/quiz.md`
- [ ] `05-permissions/cheatsheet.md`
- [ ] `scripts/captures/05-permissions.tape` and captures under `assets/captures/05-permissions/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 05 opened and reviewed

### Module 06 Processes and boot (14 lessons, 4 labs)

- [ ] `06-processes-and-boot/README.md`
- [ ] `06-processes-and-boot/01-firmware-uefi-and-post.md`
- [ ] `06-processes-and-boot/02-bootloader-and-grub.md`
- [ ] `06-processes-and-boot/03-kernel-and-initramfs.md`
- [ ] `06-processes-and-boot/04-systemd-as-pid-1.md`
- [ ] `06-processes-and-boot/05-processes-threads-states.md`
- [ ] `06-processes-and-boot/06-ps-top-htop.md`
- [ ] `06-processes-and-boot/07-signals-and-kill.md`
- [ ] `06-processes-and-boot/08-jobs-and-terminal-control.md`
- [ ] `06-processes-and-boot/09-nice-and-renice.md`
- [ ] `06-processes-and-boot/10-systemd-units-and-targets.md`
- [ ] `06-processes-and-boot/11-writing-a-systemd-service.md`
- [ ] `06-processes-and-boot/12-systemd-timers.md`
- [ ] `06-processes-and-boot/13-journalctl.md`
- [ ] `06-processes-and-boot/14-rsyslog-and-logrotate.md`
- [ ] `06-processes-and-boot/labs/lab-01-map-the-boot.md`
- [ ] `06-processes-and-boot/labs/lab-02-write-a-service.md`
- [ ] `06-processes-and-boot/labs/lab-03-signal-workshop.md`
- [ ] `06-processes-and-boot/labs/lab-04-recover-a-failed-service.md`
- [ ] `06-processes-and-boot/exercises.md`
- [ ] `06-processes-and-boot/solutions.md`
- [ ] `06-processes-and-boot/quiz.md`
- [ ] `06-processes-and-boot/cheatsheet.md`
- [ ] `scripts/captures/06-processes-and-boot.tape` and captures under `assets/captures/06-processes-and-boot/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 06 opened and reviewed

### Module 07 Packages and software (9 lessons, 3 labs)

- [ ] `07-packages-and-software/README.md`
- [ ] `07-packages-and-software/01-package-management-concepts.md`
- [ ] `07-packages-and-software/02-apt-and-dpkg.md`
- [ ] `07-packages-and-software/03-dnf-and-rpm.md`
- [ ] `07-packages-and-software/04-repositories-and-signing-keys.md`
- [ ] `07-packages-and-software/05-snap-and-flatpak.md`
- [ ] `07-packages-and-software/06-building-from-source.md`
- [ ] `07-packages-and-software/07-building-deb-and-rpm-packages.md`
- [ ] `07-packages-and-software/08-patching-and-update-strategy.md`
- [ ] `07-packages-and-software/09-third-party-repositories-and-supply-chain.md`
- [ ] `07-packages-and-software/labs/lab-01-install-and-verify.md`
- [ ] `07-packages-and-software/labs/lab-02-add-a-third-party-repository.md`
- [ ] `07-packages-and-software/labs/lab-03-build-a-package.md`
- [ ] `07-packages-and-software/exercises.md`
- [ ] `07-packages-and-software/solutions.md`
- [ ] `07-packages-and-software/quiz.md`
- [ ] `07-packages-and-software/cheatsheet.md`
- [ ] `scripts/captures/07-packages-and-software.tape` and captures under `assets/captures/07-packages-and-software/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 07 opened and reviewed

### Module 08 Storage (15 lessons, 5 labs)

- [ ] `08-storage/README.md`
- [ ] `08-storage/01-block-devices-and-device-names.md`
- [ ] `08-storage/02-partitions-mbr-and-gpt.md`
- [ ] `08-storage/03-filesystems-ext4-xfs-btrfs.md`
- [ ] `08-storage/04-mkfs-and-mount.md`
- [ ] `08-storage/05-etc-fstab-and-persistent-mounts.md`
- [ ] `08-storage/06-swap.md`
- [ ] `08-storage/07-lvm.md`
- [ ] `08-storage/08-raid.md`
- [ ] `08-storage/09-luks-encryption.md`
- [ ] `08-storage/10-nfs.md`
- [ ] `08-storage/11-samba.md`
- [ ] `08-storage/12-iscsi.md`
- [ ] `08-storage/13-quotas.md`
- [ ] `08-storage/14-san-nas-and-storage-networks.md`
- [ ] `08-storage/15-disk-troubleshooting.md`
- [ ] `08-storage/labs/lab-01-partition-and-format.md`
- [ ] `08-storage/labs/lab-02-lvm-grow-and-shrink.md`
- [ ] `08-storage/labs/lab-03-raid-rebuild.md`
- [ ] `08-storage/labs/lab-04-encrypt-a-volume.md`
- [ ] `08-storage/labs/lab-05-share-with-nfs.md`
- [ ] `08-storage/exercises.md`
- [ ] `08-storage/solutions.md`
- [ ] `08-storage/quiz.md`
- [ ] `08-storage/cheatsheet.md`
- [ ] `scripts/captures/08-storage.tape` and captures under `assets/captures/08-storage/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 08 opened and reviewed

### Module 09 Networking (18 lessons, 5 labs)

- [ ] `09-networking/README.md`
- [ ] `09-networking/01-osi-and-tcp-ip-models.md`
- [ ] `09-networking/02-mac-addresses-and-ethernet.md`
- [ ] `09-networking/03-ipv4-addressing.md`
- [ ] `09-networking/04-cidr-and-subnetting-worked-examples.md`
- [ ] `09-networking/05-ipv6-addressing.md`
- [ ] `09-networking/06-arp-icmp-tcp-udp.md`
- [ ] `09-networking/07-ports-and-services.md`
- [ ] `09-networking/08-routing-and-nat.md`
- [ ] `09-networking/09-dns-concepts.md`
- [ ] `09-networking/10-dhcp-concepts.md`
- [ ] `09-networking/11-hosts-resolv-conf-and-nsswitch.md`
- [ ] `09-networking/12-ip-and-ss.md`
- [ ] `09-networking/13-ping-traceroute-mtr-dig-curl.md`
- [ ] `09-networking/14-tcpdump.md`
- [ ] `09-networking/15-nmcli-networkmanager.md`
- [ ] `09-networking/16-netplan-systemd-networkd.md`
- [ ] `09-networking/17-bonding-vlans-and-bridges.md`
- [ ] `09-networking/18-network-troubleshooting-method.md`
- [ ] `09-networking/labs/lab-01-address-and-route-a-host.md`
- [ ] `09-networking/labs/lab-02-subnetting-drill.md`
- [ ] `09-networking/labs/lab-03-two-host-network.md`
- [ ] `09-networking/labs/lab-04-capture-and-read.md`
- [ ] `09-networking/labs/lab-05-break-dns.md`
- [ ] `09-networking/exercises.md`
- [ ] `09-networking/solutions.md`
- [ ] `09-networking/quiz.md`
- [ ] `09-networking/cheatsheet.md`
- [ ] `scripts/captures/09-networking.tape` and captures under `assets/captures/09-networking/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 09 opened and reviewed

### Module 10 Remote access (8 lessons, 3 labs)

- [ ] `10-remote-access/README.md`
- [ ] `10-remote-access/01-ssh-protocol-and-handshake.md`
- [ ] `10-remote-access/02-keys-and-key-management.md`
- [ ] `10-remote-access/03-ssh-config.md`
- [ ] `10-remote-access/04-sshd-hardening.md`
- [ ] `10-remote-access/05-scp-and-sftp.md`
- [ ] `10-remote-access/06-rsync.md`
- [ ] `10-remote-access/07-tunnels-and-port-forwarding.md`
- [ ] `10-remote-access/08-tmux.md`
- [ ] `10-remote-access/labs/lab-01-key-based-login.md`
- [ ] `10-remote-access/labs/lab-02-rsync-backup.md`
- [ ] `10-remote-access/labs/lab-03-tunnel-a-service.md`
- [ ] `10-remote-access/exercises.md`
- [ ] `10-remote-access/solutions.md`
- [ ] `10-remote-access/quiz.md`
- [ ] `10-remote-access/cheatsheet.md`
- [ ] `scripts/captures/10-remote-access.tape` and captures under `assets/captures/10-remote-access/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 10 opened and reviewed

### Module 11 Shell scripting (15 lessons, 4 labs)

- [ ] `11-shell-scripting/README.md`
- [ ] `11-shell-scripting/01-shebang-and-execution.md`
- [ ] `11-shell-scripting/02-variables-and-quoting.md`
- [ ] `11-shell-scripting/03-arguments-and-exit-codes.md`
- [ ] `11-shell-scripting/04-conditionals-and-tests.md`
- [ ] `11-shell-scripting/05-loops.md`
- [ ] `11-shell-scripting/06-functions.md`
- [ ] `11-shell-scripting/07-arrays.md`
- [ ] `11-shell-scripting/08-user-input-and-read.md`
- [ ] `11-shell-scripting/09-error-handling-and-set-options.md`
- [ ] `11-shell-scripting/10-debugging-and-shellcheck.md`
- [ ] `11-shell-scripting/11-cron-and-at.md`
- [ ] `11-shell-scripting/12-systemd-timers-for-scripts.md`
- [ ] `11-shell-scripting/13-python-for-administrators.md`
- [ ] `11-shell-scripting/14-practical-scripts-part-1.md`
- [ ] `11-shell-scripting/15-practical-scripts-part-2.md`
- [ ] `11-shell-scripting/labs/lab-01-first-script.md`
- [ ] `11-shell-scripting/labs/lab-02-argument-driven-tool.md`
- [ ] `11-shell-scripting/labs/lab-03-schedule-with-a-timer.md`
- [ ] `11-shell-scripting/labs/lab-04-script-review.md`
- [ ] `11-shell-scripting/exercises.md`
- [ ] `11-shell-scripting/solutions.md`
- [ ] `11-shell-scripting/quiz.md`
- [ ] `11-shell-scripting/cheatsheet.md`
- [ ] `scripts/captures/11-shell-scripting.tape` and captures under `assets/captures/11-shell-scripting/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 11 opened and reviewed

### Module 12 Servers and services (15 lessons, 4 labs)

- [ ] `12-servers-and-services/README.md`
- [ ] `12-servers-and-services/01-the-service-lifecycle.md`
- [ ] `12-servers-and-services/02-nginx.md`
- [ ] `12-servers-and-services/03-apache-httpd.md`
- [ ] `12-servers-and-services/04-tls-certificates.md`
- [ ] `12-servers-and-services/05-reverse-proxy-and-load-balancing.md`
- [ ] `12-servers-and-services/06-dns-server-bind.md`
- [ ] `12-servers-and-services/07-dhcp-server.md`
- [ ] `12-servers-and-services/08-file-server.md`
- [ ] `12-servers-and-services/09-postgresql.md`
- [ ] `12-servers-and-services/10-mariadb.md`
- [ ] `12-servers-and-services/11-mail-concepts.md`
- [ ] `12-servers-and-services/12-ntp-and-chrony.md`
- [ ] `12-servers-and-services/13-forward-proxy.md`
- [ ] `12-servers-and-services/14-ldap-and-freeipa.md`
- [ ] `12-servers-and-services/15-troubleshooting-services.md`
- [ ] `12-servers-and-services/labs/lab-01-nginx-site-with-tls.md`
- [ ] `12-servers-and-services/labs/lab-02-reverse-proxy.md`
- [ ] `12-servers-and-services/labs/lab-03-authoritative-dns.md`
- [ ] `12-servers-and-services/labs/lab-04-database-backup.md`
- [ ] `12-servers-and-services/exercises.md`
- [ ] `12-servers-and-services/solutions.md`
- [ ] `12-servers-and-services/quiz.md`
- [ ] `12-servers-and-services/cheatsheet.md`
- [ ] `scripts/captures/12-servers-and-services.tape` and captures under `assets/captures/12-servers-and-services/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 12 opened and reviewed

### Module 13 Security (20 lessons, 4 labs)

- [ ] `13-security/README.md`
- [ ] `13-security/01-legal-and-ethical-boundaries.md`
- [ ] `13-security/02-threat-modelling.md`
- [ ] `13-security/03-cia-triad-and-risk.md`
- [ ] `13-security/04-hardening-baseline.md`
- [ ] `13-security/05-nftables.md`
- [ ] `13-security/06-ufw.md`
- [ ] `13-security/07-firewalld.md`
- [ ] `13-security/08-selinux.md`
- [ ] `13-security/09-apparmor.md`
- [ ] `13-security/10-auditd.md`
- [ ] `13-security/11-log-analysis.md`
- [ ] `13-security/12-fail2ban.md`
- [ ] `13-security/13-file-integrity-monitoring.md`
- [ ] `13-security/14-vulnerability-and-patch-management.md`
- [ ] `13-security/15-encryption-at-rest-and-in-transit.md`
- [ ] `13-security/16-backups-and-recovery-security.md`
- [ ] `13-security/17-cis-benchmarks.md`
- [ ] `13-security/18-common-misconfigurations.md`
- [ ] `13-security/19-privilege-escalation-from-a-defenders-view.md`
- [ ] `13-security/20-incident-response.md`
- [ ] `13-security/labs/lab-01-firewall-a-host.md`
- [ ] `13-security/labs/lab-02-read-an-avc-denial.md`
- [ ] `13-security/labs/lab-03-audit-a-login-attack.md`
- [ ] `13-security/labs/lab-04-integrity-and-response.md`
- [ ] `13-security/exercises.md`
- [ ] `13-security/solutions.md`
- [ ] `13-security/quiz.md`
- [ ] `13-security/cheatsheet.md`
- [ ] `scripts/captures/13-security.tape` and captures under `assets/captures/13-security/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 13 opened and reviewed

### Module 14 DevOps (12 lessons, 4 labs)

- [ ] `14-devops/README.md`
- [ ] `14-devops/01-git-fundamentals.md`
- [ ] `14-devops/02-github-workflow-and-prs.md`
- [ ] `14-devops/03-docker-fundamentals.md`
- [ ] `14-devops/04-docker-images-and-dockerfiles.md`
- [ ] `14-devops/05-docker-compose.md`
- [ ] `14-devops/06-podman-and-rootless.md`
- [ ] `14-devops/07-kubernetes-fundamentals.md`
- [ ] `14-devops/08-ansible-fundamentals.md`
- [ ] `14-devops/09-terraform-introduction.md`
- [ ] `14-devops/10-cicd-pipelines.md`
- [ ] `14-devops/11-infrastructure-as-code-principles.md`
- [ ] `14-devops/12-secrets-management.md`
- [ ] `14-devops/labs/lab-01-first-pipeline.md`
- [ ] `14-devops/labs/lab-02-compose-a-stack.md`
- [ ] `14-devops/labs/lab-03-ansible-a-fleet.md`
- [ ] `14-devops/labs/lab-04-container-hardening.md`
- [ ] `14-devops/exercises.md`
- [ ] `14-devops/solutions.md`
- [ ] `14-devops/quiz.md`
- [ ] `14-devops/cheatsheet.md`
- [ ] `scripts/captures/14-devops.tape` and captures under `assets/captures/14-devops/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 14 opened and reviewed

### Module 15 Datacenter and operations (12 lessons, 4 labs)

- [ ] `15-datacenter-and-operations/README.md`
- [ ] `15-datacenter-and-operations/01-server-hardware.md`
- [ ] `15-datacenter-and-operations/02-out-of-band-management.md`
- [ ] `15-datacenter-and-operations/03-virtualisation-and-kvm.md`
- [ ] `15-datacenter-and-operations/04-cloud-models.md`
- [ ] `15-datacenter-and-operations/05-monitoring-with-prometheus.md`
- [ ] `15-datacenter-and-operations/06-dashboards-with-grafana.md`
- [ ] `15-datacenter-and-operations/07-centralised-logging.md`
- [ ] `15-datacenter-and-operations/08-high-availability.md`
- [ ] `15-datacenter-and-operations/09-backup-and-disaster-recovery.md`
- [ ] `15-datacenter-and-operations/10-capacity-planning.md`
- [ ] `15-datacenter-and-operations/11-change-management.md`
- [ ] `15-datacenter-and-operations/12-documentation-and-runbooks.md`
- [ ] `15-datacenter-and-operations/labs/lab-01-kvm-guest.md`
- [ ] `15-datacenter-and-operations/labs/lab-02-prometheus-grafana.md`
- [ ] `15-datacenter-and-operations/labs/lab-03-restore-drill.md`
- [ ] `15-datacenter-and-operations/labs/lab-04-write-a-runbook.md`
- [ ] `15-datacenter-and-operations/exercises.md`
- [ ] `15-datacenter-and-operations/solutions.md`
- [ ] `15-datacenter-and-operations/quiz.md`
- [ ] `15-datacenter-and-operations/cheatsheet.md`
- [ ] `scripts/captures/15-datacenter-and-operations.tape` and captures under `assets/captures/15-datacenter-and-operations/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 15 opened and reviewed

### Module 16 Performance and troubleshooting (11 lessons, 4 labs)

- [ ] `16-performance-and-troubleshooting/README.md`
- [ ] `16-performance-and-troubleshooting/01-a-repeatable-method.md`
- [ ] `16-performance-and-troubleshooting/02-cpu-analysis.md`
- [ ] `16-performance-and-troubleshooting/03-memory-analysis.md`
- [ ] `16-performance-and-troubleshooting/04-disk-and-io-analysis.md`
- [ ] `16-performance-and-troubleshooting/05-network-analysis.md`
- [ ] `16-performance-and-troubleshooting/06-vmstat-iostat-sar-free-lsof.md`
- [ ] `16-performance-and-troubleshooting/07-strace-and-profiling.md`
- [ ] `16-performance-and-troubleshooting/08-kernel-parameters-sysctl.md`
- [ ] `16-performance-and-troubleshooting/09-recovering-a-system-that-will-not-boot.md`
- [ ] `16-performance-and-troubleshooting/10-broken-system-scenarios.md`
- [ ] `16-performance-and-troubleshooting/11-observability-tools-overview.md`
- [ ] `16-performance-and-troubleshooting/labs/lab-01-find-the-bottleneck.md`
- [ ] `16-performance-and-troubleshooting/labs/lab-02-fill-the-disk.md`
- [ ] `16-performance-and-troubleshooting/labs/lab-03-boot-failure-rescue.md`
- [ ] `16-performance-and-troubleshooting/labs/lab-04-scenario-gauntlet.md`
- [ ] `16-performance-and-troubleshooting/exercises.md`
- [ ] `16-performance-and-troubleshooting/solutions.md`
- [ ] `16-performance-and-troubleshooting/quiz.md`
- [ ] `16-performance-and-troubleshooting/cheatsheet.md`
- [ ] `scripts/captures/16-performance-and-troubleshooting.tape` and captures under `assets/captures/16-performance-and-troubleshooting/`
- [ ] Every command in the module run in a clean lab; every output verified
- [ ] Module review: beginner reread, broken-link check, `PROGRESS.md` updated
- [ ] Pull request for module 16 opened and reviewed

## Phase 4: extras

Schedules:

- [ ] `schedule/24-week-plan.md`
- [ ] `schedule/12-week-intensive.md`
- [ ] `schedule/checkpoints.md`

Role paths:

- [ ] `schedule/role-paths/sysadmin.md`
- [ ] `schedule/role-paths/devops.md`
- [ ] `schedule/role-paths/security.md`
- [ ] `schedule/role-paths/networking.md`
- [ ] `schedule/role-paths/support.md`

Cheat sheets:

- [ ] `cheatsheets/navigation-and-files.md`
- [ ] `cheatsheets/text-processing.md`
- [ ] `cheatsheets/users-and-permissions.md`
- [ ] `cheatsheets/processes-and-systemd.md`
- [ ] `cheatsheets/packages-and-updates.md`
- [ ] `cheatsheets/storage-and-filesystems.md`
- [ ] `cheatsheets/networking.md`
- [ ] `cheatsheets/remote-access-and-ssh.md`
- [ ] `cheatsheets/bash-scripting.md`
- [ ] `cheatsheets/security-and-firewalls.md`
- [ ] `cheatsheets/git-containers-ansible.md`

Reference:

- [ ] `reference/glossary.md`
- [ ] `reference/command-index.md`
- [ ] `reference/filesystem-map.md`
- [ ] `reference/ports.md`
- [ ] `reference/signals.md`
- [ ] `reference/boot-parameters.md`
- [ ] `reference/exit-codes.md`

Resources:

- [ ] `resources/official-documentation.md`
- [ ] `resources/free-books.md`
- [ ] `resources/courses.md`
- [ ] `resources/practice-platforms.md`
- [ ] `resources/videos.md`
- [ ] `resources/certification-map.md`
- [ ] `resources/link-check-log.md`

Projects (each folder holds `README.md`, `rubric.md`, and `verify.sh` where verification can be automated):

- [ ] `projects/01-system-report-script/README.md`
- [ ] `projects/01-system-report-script/rubric.md`
- [ ] `projects/01-system-report-script/verify.sh`
- [ ] `projects/02-user-onboarding-automation/README.md`
- [ ] `projects/02-user-onboarding-automation/rubric.md`
- [ ] `projects/02-user-onboarding-automation/verify.sh`
- [ ] `projects/03-backup-and-restore-system/README.md`
- [ ] `projects/03-backup-and-restore-system/rubric.md`
- [ ] `projects/03-backup-and-restore-system/verify.sh`
- [ ] `projects/04-log-analyser/README.md`
- [ ] `projects/04-log-analyser/rubric.md`
- [ ] `projects/04-log-analyser/verify.sh`
- [ ] `projects/05-hardened-ssh-bastion/README.md`
- [ ] `projects/05-hardened-ssh-bastion/rubric.md`
- [ ] `projects/05-hardened-ssh-bastion/verify.sh`
- [ ] `projects/06-web-server-with-tls/README.md`
- [ ] `projects/06-web-server-with-tls/rubric.md`
- [ ] `projects/06-web-server-with-tls/verify.sh`
- [ ] `projects/07-dns-and-dhcp-lab-network/README.md`
- [ ] `projects/07-dns-and-dhcp-lab-network/rubric.md`
- [ ] `projects/07-dns-and-dhcp-lab-network/verify.sh`
- [ ] `projects/08-lvm-and-raid-storage-server/README.md`
- [ ] `projects/08-lvm-and-raid-storage-server/rubric.md`
- [ ] `projects/08-lvm-and-raid-storage-server/verify.sh`
- [ ] `projects/09-monitoring-stack/README.md`
- [ ] `projects/09-monitoring-stack/rubric.md`
- [ ] `projects/09-monitoring-stack/verify.sh`
- [ ] `projects/10-ansible-managed-fleet/README.md`
- [ ] `projects/10-ansible-managed-fleet/rubric.md`
- [ ] `projects/10-ansible-managed-fleet/verify.sh`
- [ ] `projects/11-containerised-app-with-ci/README.md`
- [ ] `projects/11-containerised-app-with-ci/rubric.md`
- [ ] `projects/11-containerised-app-with-ci/verify.sh`
- [ ] `projects/12-capstone-small-company-datacenter/README.md`
- [ ] `projects/12-capstone-small-company-datacenter/rubric.md`
- [ ] `projects/12-capstone-small-company-datacenter/verify.sh`

README and presentation:

- [ ] `README.md` final version: banner, introduction, audience, roadmap, module table, quick start, study guidance, progress checklist, lab setup, contribution notes
- [ ] `assets/roadmap.svg` redrawn to match the final module list
- [ ] `MAINTAINERS/ATTRIBUTIONS.md` complete for every third-party asset and quoted source

## Phase 5: verification

- [ ] Run every command and script in a fresh Ubuntu 26.04 LTS lab; fix every failure
- [ ] Run every command and script in a fresh Rocky Linux 10 lab; fix every failure
- [ ] `scripts/check-structure.sh` passes
- [ ] `scripts/check-lessons.sh` passes: every lesson has all seventeen required sections
- [ ] `scripts/check-no-emoji.sh` passes
- [ ] `scripts/check-secrets.sh` passes
- [ ] `scripts/check-placeholders.sh` passes: no TODO, TBD, coming soon, lorem ipsum
- [ ] `scripts/check-links.sh` passes on internal and external links
- [ ] Mermaid renders: every diagram checked in light and dark theme
- [ ] ShellCheck clean on every script under `scripts/`, `projects/` and lesson code blocks extracted by the checker
- [ ] `MAINTAINERS/COVERAGE.md` maps every topic in brief sections 5 and 6 to the file that covers it, with no gaps
- [ ] Beginner reread of at least two lessons per module; difficulty jumps fixed
- [x] `PROGRESS.md` fully checked
- [ ] `MAINTAINERS/OPEN-ISSUES.md` lists everything unverified, untested or missing
- [ ] Final report to the owner: finished, remaining, blocked

## Definition of done

Every box above is ticked, the coverage map has no gaps, all checks pass, and the open issues file lists what is honestly incomplete. Until then the repository is a work in progress and says so in `README.md`.
