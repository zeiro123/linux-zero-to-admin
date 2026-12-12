---
title: Cloud instances and cost safety
module: 00
lesson: 09
difficulty: beginner
time: 40 minutes
prerequisites: [00-04]
---

# Cloud instances and cost safety

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 40 minutes |
| Prerequisites | Lesson 00.04 |

## What you will be able to do

- Explain the shared responsibility model and what it means for a Linux administrator.
- Create one disposable instance with a fixed expiry and a billing alert in place first.
- Connect with a key pair and disable password authentication.
- Destroy the instance and prove that nothing is still billing.

## Why it matters

A test instance left running over a weekend is a bill, not an incident; a test instance left running with a default password and port 22 open to the world is an incident. Both come from the same habit: creating a resource before deciding how it will be removed.

The cost lesson is not about money. It is about the operational discipline of naming an expiry before you start.

## In plain language

A cloud instance is a server you rent by the hour, in a building you never visit, reachable from anywhere.

Renting a car is fine if you know when you are returning it. The trouble starts when you park it and forget. The meter runs whether you are driving or not, and the keys are in it.

## Technically

A cloud provider offers compute, storage and networking as a service. You choose a **region** (a geographic area with datacentres), an **image** (a prebuilt operating system), an **instance type** (CPU, memory and network), a **network** and a **firewall** policy. The provider virtualises hardware; you still administer the operating system.

Under the **shared responsibility model**, the provider secures the physical facility, the hypervisor and the network fabric; you secure the operating system, the accounts, the firewall rules and the data. Most cloud breaches are failures on the customer side of that line.

Billing has three parts that catch people out:

| Charge | Why it surprises people |
|---|---|
| Running time | Billed per second or minute while the instance exists, not while it is busy |
| Storage | Billed for volumes even when the instance is stopped |
| Public IPv4 address | Increasingly billed separately, and charged for as long as it is attached |

## Diagram

```mermaid
flowchart TD
    A[Billing alert created] --> B[Key pair generated]
    B --> C[Instance created with expiry tag]
    C --> D[Firewall: SSH from your address only]
    D --> E[First login: update, create user, disable root]
    E --> F[Work finished]
    F --> G[Snapshot if needed]
    G --> H[Destroy instance and volume]
    H --> I[Verify: no resources, no charges]
```

The order matters. Alert first, removal last, verification after removal.

## Commands

### ssh-keygen

Purpose: create a key pair for authentication.

```bash
ssh-keygen -t ed25519 -f ~/.ssh/labkey -C "lab@example"
```

| Option | Meaning |
|---|---|
| `-t ed25519` | Key type: modern, short, fast |
| `-f` | File to write; the public key gets `.pub` appended |
| `-C` | Comment stored in the key, usually who and where |

Output from the lab system:

```text
256 SHA256:oMWyAtGmwimVQmWaUlqUz38YeL2DImDVb9fOdIraAEQ lab@example (ED25519)
```

That line is from `ssh-keygen -lf` on the public key: bit length, fingerprint, comment, type. The fingerprint is what you compare when a provider shows you one.

File permissions matter. The private key must be readable only by you:

```text
-rw------- 1 student student 399 Dec 12 19:21 /tmp/labkey
-rw-r--r-- 1 student student  93 Dec 12 19:21 /tmp/labkey.pub
```

Line by line: `600` on the private key, `644` on the public key. If the private key is group or world readable, `ssh` refuses to use it. That is a feature: it makes accidents visible.

### ssh

Purpose: connect to a remote shell.

```bash
ssh -i ~/.ssh/labkey student@203.0.113.10
```

| Option | Meaning |
|---|---|
| `-i` | Identity file |
| `-p` | Port on the server; default 22 |
| `-v` | Verbose; repeat for more detail when diagnosing |

The address `203.0.113.10` is from the documentation range reserved for examples. Substitute the address the provider gives you.

### Provider command line tools

Each provider has a CLI that makes instances reproducible. They are covered in module 15; the shape is the same everywhere: create, tag, connect, destroy.

```bash
# Examples of the shape only; substitute your provider's tool.
aws ec2 describe-instances --filters "Name=tag:expires,Values=*"
az vm list --query "[].{name:name,rg:resourceGroup}"
gcloud compute instances list
```

These commands were not run while writing this lesson: they require an account with a billing relationship. The lesson states the procedure and the controls; the exact flags belong to the provider's own documentation, which changes often.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.ssh/id_ed25519` | Default private key |
| `~/.ssh/id_ed25519.pub` | Default public key, the part you upload |
| `~/.ssh/config` | Per-host settings; module 10 covers it properly |
| `~/.ssh/known_hosts` | Server fingerprints you have accepted |

| Provider concept | What it controls | Lab value |
|---|---|---|
| Instance type | CPU and memory | Smallest that runs the distribution |
| Security group | Inbound and outbound rules | SSH from your address only; nothing else |
| Key pair | Login credential | Your public key, never a shared one |
| Tag | Metadata for cost and expiry | `expires=2026-12-20` |
| Volume | Persistent disk | Delete on termination for a lab |

## Guided walkthrough

1. Create the account, and before creating anything else set a billing alert at the lowest threshold the provider allows.
2. Generate a key pair and read the fingerprint.

   ```bash
   ssh-keygen -t ed25519 -f ~/.ssh/labkey -C "lab@example"
   ssh-keygen -lf ~/.ssh/labkey.pub
   ```

3. Create one instance: smallest type, Ubuntu 26.04 LTS image, a name containing the expiry date, your public key, and a security group allowing SSH only from your current address.
4. Connect and confirm what you are on.

   ```bash
   ssh -i ~/.ssh/labkey ubuntu@203.0.113.10
   cat /etc/os-release | head -2
   systemd-detect-virt
   ```

   Expect the provider's own virtualisation string, not `none`.

5. In the first five minutes: update, create your own user if the image does not, and disable password authentication for root.
6. Note the instance's public address in your lab notes with its expiry date, then do the work you came for.
7. Destroy the instance, delete the volume if it is not set to delete on termination, and release the IP address if it was reserved.
8. Verify: the console shows no running instances, no unattached volumes, no reserved addresses.

## Common mistakes

### A bill for an instance you thought was stopped

Cause: stopped instances usually still bill for attached storage, and reserved addresses bill while reserved.

Fix: destroy rather than stop, set volumes to delete on termination, and release addresses. Check the billing page, not the instance list.

### `Permission denied (publickey)`

Cause: the wrong key, the wrong user, or a key uploaded for a different instance.

Fix: check the username the image expects, which is often `ubuntu`, `rocky` or `ec2-user`, not your local name. Use `ssh -v` and read which key was offered.

### Port 22 open to the world and a password login

Cause: the default security group, or a quick rule added to test something.

Fix: restrict the source to your own address, disable password authentication, and use keys. Module 10 covers the server side in detail.

### `WARNING: UNPROTECTED PRIVATE KEY FILE`

Cause: the key file is readable by others.

Fix: `chmod 600` the private key. Never copy a private key to another machine to work around this.

## Security notes

- Create the alert before the resource. It is the one control you cannot add retroactively.
- Treat a public IP as hostile from the first second: no default passwords, no unpatched services.
- Use tags with expiry dates; they are visible in a bill and in an audit.
- Never put cloud credentials in a repository, an image or a shell history. Module 14 covers secrets management.
- Destroy what you created, and verify destruction. A forgotten resource is a standing finding in any review.

## Who uses this

- System administrators: extend the same discipline to on-premise change records.
- DevOps engineers: infrastructure as code is this checklist written down and reviewed.
- Network engineers: security groups and route tables are the new firewall.
- Security practitioners: the shared responsibility line is where most incidents sit.
- Support staff: knowing cost controls prevents the "just spin one up" habit.

## Debian and RHEL differences

| Task | Debian-based image | RHEL-based image |
|---|---|---|
| Default login user | `ubuntu` or `debian` | `rocky`, `almalinux` or `ec2-user` |
| First update | `sudo apt update && sudo apt upgrade` | `sudo dnf upgrade` |
| Cloud-init location | `/etc/cloud/` | `/etc/cloud/` |
| Firewall | ufw usually absent | firewalld usually present |

## Exercises

**Beginner.** Generate a key pair, record its fingerprint, and explain the difference between the private and public files.

**Intermediate.** Write your own creation checklist, in order, including the alert, the expiry tag, the firewall rule and the removal step.

**Challenge.** Simulate the failure: describe, in a paragraph, what a reviewer would find if an instance were stopped rather than destroyed, with a volume and a reserved address attached. Name the three line items on the bill.

## Knowledge check

1. What does the shared responsibility model put on you?
2. Why is a stopped instance not necessarily free?
3. What must exist before you create the first resource?
4. Why does `ssh` refuse a private key with mode 644?
5. What is the last step of the lifecycle, and why is it a step?

## Summary and further reading

A cloud instance is a rented machine with a meter. Decide the expiry first, set the alert, restrict the firewall to your own address, log in with a key, and destroy and verify at the end. The technical work is the same as on any Linux server; the discipline is what differs.

- Ubuntu cloud images: <https://cloud-images.ubuntu.com/>
- NIST cloud computing definition: <https://csrc.nist.gov/pubs/sp/800/145/final>
- Documentation address ranges (RFC 5737): <https://datatracker.ietf.org/doc/html/rfc5737>

## Navigation

Previous: [Containers as a throwaway lab](08-containers-as-a-lab.md)
Next: [Snapshots, clones and lab recovery](10-snapshots-clones-and-lab-recovery.md)
Module: [Module 00 overview](README.md)
