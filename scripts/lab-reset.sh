#!/usr/bin/env bash
# Restore a lab virtual machine to a named snapshot.
#
# Usage: scripts/lab-reset.sh <vm-name> <snapshot-name> [--yes]
#
# Works with VirtualBox when VBoxManage is on PATH, and with libvirt when
# virsh is. Refuses to act if the machine or the snapshot is missing, so a
# typo fails before anything is changed.
set -euo pipefail

usage() {
  cat >&2 <<'EOF'
usage: scripts/lab-reset.sh <vm-name> <snapshot-name> [--yes]

  --yes   do not ask for confirmation (for non-interactive lab scripts)
EOF
  exit 2
}

[ "$#" -ge 2 ] || usage
vm=$1
snap=$2
assume_yes=${3:-}

if [ "$assume_yes" != "" ] && [ "$assume_yes" != "--yes" ]; then
  usage
fi

if command -v VBoxManage >/dev/null 2>&1; then
  backend=vbox
elif command -v virsh >/dev/null 2>&1; then
  backend=kvm
else
  echo "error: neither VBoxManage nor virsh found on PATH" >&2
  exit 1
fi

case "$backend" in
  vbox)
    if ! grep -q "\"$vm\"" <<< "$(VBoxManage list vms)"; then
      echo "error: no VirtualBox machine named '$vm'" >&2
      exit 1
    fi
    if ! grep -q -- "$snap" <<< "$(VBoxManage snapshot "$vm" list)"; then
      echo "error: machine '$vm' has no snapshot matching '$snap'" >&2
      echo "available snapshots:" >&2
      VBoxManage snapshot "$vm" list >&2
      exit 1
    fi
    echo "about to restore '$vm' to snapshot '$snap' (VirtualBox)"
    if [ "$assume_yes" != "--yes" ]; then
      printf 'type the machine name to confirm: '
      read -r answer
      [ "$answer" = "$vm" ] || { echo "aborted"; exit 1; }
    fi
    VBoxManage snapshot "$vm" restore "$snap"
    ;;
  kvm)
    if ! virsh dominfo "$vm" >/dev/null 2>&1; then
      echo "error: no libvirt domain named '$vm'" >&2
      exit 1
    fi
    if ! grep -qx -- "$snap" <<< "$(virsh snapshot-list "$vm" --name)"; then
      echo "error: domain '$vm' has no snapshot named '$snap'" >&2
      echo "available snapshots:" >&2
      virsh snapshot-list "$vm" --name >&2
      exit 1
    fi
    echo "about to restore '$vm' to snapshot '$snap' (libvirt)"
    if [ "$assume_yes" != "--yes" ]; then
      printf 'type the machine name to confirm: '
      read -r answer
      [ "$answer" = "$vm" ] || { echo "aborted"; exit 1; }
    fi
    virsh snapshot-revert "$vm" "$snap"
    ;;
esac

echo "done: '$vm' is at snapshot '$snap'"
