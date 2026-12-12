# Module 00 cheat sheet

One page for revision. Every command here is taught in module 00.

## Identify a system

```bash
cat /etc/os-release            # distribution and version, both families
cat /etc/redhat-release        # RHEL family release string
uname -r                       # kernel release
uname -m                       # architecture
hostnamectl                    # hostname, virtualisation, OS (systemd)
systemd-detect-virt            # kvm, wsl, none, or a container runtime
free -h                        # memory; watch "available"
df -h /                        # root filesystem capacity
nproc                          # logical CPUs
ip -br addr                    # addresses, one line per interface
```

## Verify a download

```bash
sha256sum file.iso             # print the digest
sha256sum -c SHA256SUMS        # compare against the vendor list
echo $?                        # 1 on mismatch with GNU coreutils
sha256sum --version            # check which implementation you have
```

## VirtualBox

```bash
VBoxManage --version
VBoxManage list vms
VBoxManage hostonlyif create
VBoxManage hostonlyif ipconfig vboxnet0 --ip 192.168.56.1 --netmask 255.255.255.0
VBoxManage snapshot ubu-lab take NAME "reason"
VBoxManage snapshot ubu-lab list
VBoxManage snapshot ubu-lab restore NAME
VBoxManage clonevm ubu-lab --name COPY --register --mode all
VBoxManage export ubu-lab --output lab.ova
VBoxManage import lab.ova --vsys 0 --vmname RESTORED
```

## KVM

```bash
virsh list --all
virsh snapshot-create-as NAME SNAP "reason"
virsh snapshot-list NAME
virsh snapshot-revert NAME SNAP
virsh dumpxml NAME > NAME.xml
```

## WSL

```powershell
wsl --install
wsl --status
wsl --list --verbose
wsl --list --online
wsl --install -d Ubuntu
wsl --shutdown
```

```bash
ps -p 1 -o comm=               # systemd or not
cat /etc/wsl.conf              # [boot] systemd=true
```

## Containers

```bash
docker --version
docker run --rm ubuntu:26.04 cat /etc/os-release
docker run --rm -it ubuntu:26.04 bash
docker run --rm -v "$PWD/work:/work" IMAGE cmd
docker ps -a
docker system df
docker image prune -f
```

## SSH keys

```bash
ssh-keygen -t ed25519 -f ~/.ssh/labkey -C "who@where"
ssh-keygen -lf ~/.ssh/labkey.pub
chmod 600 ~/.ssh/labkey
ssh -i ~/.ssh/labkey user@host
```

## Safety

- Snapshot before storage, boot or network changes.
- NAT plus host-only; bridging is the exception.
- Billing alert before the first cloud resource; destroy and verify.
- Never test against anything you do not own or have written permission to test.
