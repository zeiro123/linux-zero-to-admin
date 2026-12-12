# Missing screenshots

Screenshots that the text needs but that were not captured, because the authoring environment has no graphical desktop. Each entry has the exact steps so the owner can take it.

Naming when captured: `assets/images/00-<lesson>-<short-name>.png`. Then add the image to the lesson with alt text, and remove the entry here.

## 00.03 Installing VirtualBox

1. Open the VirtualBox Manager with no machines selected.
   File: `00-03-virtualbox-manager.png`
2. Open the "Create Virtual Machine" dialog, filled with: name `ubu-lab`, type Linux, version Ubuntu (64-bit), 4 GB RAM, 2 CPUs.
   File: `00-03-create-vm-dialog.png`
3. Open Settings, Storage, with the installer ISO attached to the optical drive.
   File: `00-03-storage-iso-attached.png`
4. Open Settings, Network, showing adapter 1 NAT and adapter 2 host-only.
   File: `00-03-network-adapters.png`

## 00.04 Installing Ubuntu Server 26.04 LTS

1. The installer's first screen, "Try or install Ubuntu Server".
   File: `00-04-installer-start.png`
2. The storage layout screen with "Use an entire disk" selected.
   File: `00-04-storage-layout.png`
3. The profile screen with the user fields filled, fictional values.
   File: `00-04-profile.png`
4. The SSH setup screen with "Install OpenSSH server" ticked.
   File: `00-04-ssh-setup.png`
5. The first login prompt after reboot.
   File: `00-04-first-login.png`

## 00.05 Installing Rocky Linux 10

1. The installer's installation summary screen.
   File: `00-05-installation-summary.png`
2. The software selection screen.
   File: `00-05-software-selection.png`
3. The user creation screen, fictional values.
   File: `00-05-user-creation.png`

## 00.06 Installing Kali Linux

1. The Kali installer's main menu.
   File: `00-06-installer-menu.png`
2. The default credentials note in the installer.
   File: `00-06-default-credentials.png`

## 00.07 WSL

1. PowerShell running `wsl --install` with the reboot prompt.
   File: `00-07-wsl-install.png`
2. The Ubuntu first-run username and password prompt.
   File: `00-07-wsl-first-run.png`

## Rules

- Fictional names, generic hostnames, no real addresses on screen.
- Crop to the dialog; no desktop background, no taskbar notifications.
- PNG, lossless, under 300 KB each.
- Describe the screen in the alt text: what the reader should see, not "screenshot".
