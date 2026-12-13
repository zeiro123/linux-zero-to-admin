# Module 07 cheat sheet

One page for revision. Every command here is taught in module 07.

## Debian family

```bash
apt update                        # indexes only
apt upgrade                       # newer versions, no removals
apt full-upgrade                  # may remove to satisfy
apt install PKG                   apt install ./file.deb
apt remove PKG                    # keeps configuration
apt purge PKG                     # removes configuration
apt list --upgradable             apt-cache policy PKG
apt-mark hold PKG                 apt-mark showhold
dpkg -l                           dpkg-query -W -f='${Package} ${Version}\n'
dpkg -L PKG                       dpkg -S /path/to/file
dpkg -s PKG                       dpkg -I file.deb
dpkg -i file.deb                  dpkg --configure -a
apt --fix-broken install          apt clean
dpkg-deb --build stage out.deb    dpkg-deb -c out.deb
```

## RHEL family

```bash
dnf check-update                  dnf upgrade --security
dnf install PKG                   dnf install ./file.rpm
dnf remove PKG                    dnf history | head
dnf history undo ID               dnf repolist --all
rpm -qa                           rpm -qi PKG
rpm -ql PKG                       rpm -qf /path/to/file
rpm -V PKG                        rpm -Va
rpmbuild -bb SPECS/x.spec         rpm -qpl out.rpm
```

## Repository files

```text
# /etc/apt/sources.list.d/vendor.sources
Types: deb
URIs: https://vendor.example.invalid/apt
Suites: stable
Components: main
Signed-By: /etc/apt/keyrings/vendor.gpg

# /etc/yum.repos.d/vendor.repo
[vendor]
name=Vendor
baseurl=https://vendor.example.invalid/rpm
enabled=1
gpgcheck=1
gpgkey=file:///etc/pki/rpm-gpg/vendor.asc
```

## Source builds

```bash
./configure --prefix=/usr/local
make -j"$(nproc)"
make install DESTDIR=/tmp/stage
find /tmp/stage -type f
```

## Patching

```bash
apt list --upgradable              dnf updateinfo list security
needrestart -b                     dnf needs-restarting -r
unattended-upgrade --dry-run -d
```

## Trust checks

```bash
gpg --show-keys --with-fingerprint key.asc
ls /etc/apt/sources.list.d/ /etc/yum.repos.d/
rpm -q gpg-pubkey --qf '%{VERSION}-%{RELEASE}\n'
dpkg -I pkg.deb                    rpm -qp --scripts pkg.rpm
```
