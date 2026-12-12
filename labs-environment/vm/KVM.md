# Building the lab with KVM and libvirt

Use this on a Linux host. The commands assume libvirt, qemu-kvm and virt-install are installed and your user is in the `libvirt` group.

## Network

```bash
virsh net-list --all
virsh net-start default
virsh net-autostart default
```

The default NAT network gives guests addresses in 192.168.122.0/24 and outbound access.

## Create a guest

```bash
sudo virt-install \
  --name ubu-lab \
  --memory 4096 \
  --vcpus 2 \
  --disk size=25,format=qcow2 \
  --cdrom ~/isos/ubuntu-26.04-live-server-amd64.iso \
  --os-variant ubuntu26.04 \
  --network network=default \
  --graphics spice
```

If `--os-variant ubuntu26.04` is rejected, list the variants your libvirt knows with `osinfo-query os` and choose the closest.

## Snapshots

```bash
virsh snapshot-create-as ubu-lab fresh-install "clean install"
virsh snapshot-list ubu-lab
virsh snapshot-revert ubu-lab fresh-install
```

Snapshots on qcow2 keep the disk inside one file; copying that file is a complete backup of the guest.
