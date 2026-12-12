---
title: Containers as a throwaway lab
module: 00
lesson: 08
difficulty: beginner
time: 35 minutes
prerequisites: [00-02]
---

# Containers as a throwaway lab

| | |
|---|---|
| Difficulty | Beginner |
| Estimated time | 35 minutes |
| Prerequisites | Lesson 00.02 |

## What you will be able to do

- Run a disposable Linux shell in one command and remove every trace afterwards.
- Explain what an image is, what a container is, and where the boundary of that isolation lies.
- Recognise the lessons a container cannot honestly teach, and name the reason.
- Use bind mounts to pass files between your machine and a container.

## Why it matters

A change to a script needs testing against three distributions. With virtual machines that is an hour of downloads and snapshots. With containers it is three commands and no permanent state. Administrators who can reach for the right tool at the right moment work visibly faster than those who cannot.

The same tool is also how most software is now shipped, so the concepts appear in module 14 whether you want them or not.

## In plain language

A virtual machine is a house. A container is a tent: quick to put up, easy to move, and it does not have plumbing.

You would not dig foundations to sleep one night. You would not live in a tent for a year either. Containers are tents: perfect for one night, wrong for a building project.

## Technically

An **image** is a read-only filesystem plus metadata. It is built in layers; each layer is a set of changes, and layers are shared between images, which is why three Ubuntu containers cost one Ubuntu download.

A **container** is a running process, or a small group of processes, started from an image with a writable layer on top. Isolation comes from kernel features: **namespaces** control what the process can see (process IDs, network interfaces, mount points, hostnames), and **control groups** limit what it can use (CPU, memory, I/O).

There is no second kernel and no boot. The first process in the container becomes PID 1, and when it exits the container stops. Nothing supervises it unless you add something to do so.

That design explains every limitation in this lesson: no boot, no kernel modules, no block devices, no LVM or RAID, and systemd only works if you deliberately run it and the image supports it.

## Diagram

```mermaid
flowchart TD
    I[Image: read-only layers] --> C[Container: writable layer]
    C --> P[Process as PID 1]
    P --> NS[Namespaces: pid, net, mnt, uts, ipc]
    P --> CG[Control groups: cpu, memory, io]
    K[Host kernel] --- NS
    K --- CG
    C -->|stop| D[Writable layer discarded with --rm]
```

The container is the writable layer plus a process; the kernel is shared; the only boundary is namespaces and cgroups.

## Commands

### docker --version

Purpose: report the client version. The client can talk to a newer or older daemon.

```text
Docker version 29.9.3, build 5457199
```

Line by line: version, then the build identifier. If `docker` is present but the daemon is not running, every other command fails with a connection error, which is the most common first problem.

### docker run

Purpose: create and start a container from an image.

Syntax: `docker run [options] <image> [command]`

| Option | Effect |
|---|---|
| `--rm` | Delete the container when it exits |
| `-it` | Interactive terminal: keep stdin open and allocate a TTY |
| `--name` | Give the container a name instead of a random one |
| `-v <host>:<container>` | Bind mount a host directory |
| `-p <host>:<container>` | Publish a container port on the host |
| `--network` | Attach to a network |

```bash
docker run --rm ubuntu:26.04 cat /etc/os-release
```

```text
PRETTY_NAME="Ubuntu 26.04.1 LTS"
NAME="Ubuntu"
VERSION_ID="26.04"
VERSION="26.04.1 LTS (Resolute Raccoon)"
```

Line by line: `run` creates a container from `ubuntu:26.04`, runs `cat /etc/os-release` inside it, prints the output to your terminal, and removes the container because of `--rm`. The image is the Ubuntu base filesystem; you are reading the distribution's own identity file, not the host's.

The same command against the other two baselines:

```text
Rocky Linux release 10.3 (Red Quartz)
```

```text
PRETTY_NAME="Kali GNU/Linux Rolling"
NAME="Kali GNU/Linux"
```

Line by line: each image is its own distribution. `ubuntu:26.04`, `rockylinux/rockylinux:10` and `kalilinux/kali-rolling` are the tags used by `labs-environment/compose.yaml`, and all three resolved when this lesson was written.

### docker run: an interactive shell

```bash
docker run --rm -it ubuntu:26.04 bash
```

`-it` is what makes it a shell you can type into. Without both flags, `bash` sees no terminal and exits immediately. Type `exit` to leave, and the container is removed.

### PID 1 inside a container

```bash
docker run --rm ubuntu:26.04 ps -ef
```

```text
UID          PID    PPID  C STIME TTY          TIME CMD
root           1       0 33 16:32 ?        00:00:00 ps -ef
```

Line by line: there is exactly one process, and it is `ps` itself, with PID 1. There is no init, no systemd, no cron, no login shell. This is the clearest demonstration of what a container is: your command is the whole system.

### Why systemctl fails

```bash
docker run --rm ubuntu:26.04 systemctl status
```

```text
docker: Error response from daemon: failed to create task for container: failed to create shim task: OCI runtime create failed: runc create failed: unable to start container process: error during container init: exec: "systemctl": executable file not found in $PATH
```

Line by line: the base image does not contain the `systemctl` binary at all. Even in images that do ship systemd, it is not running as PID 1, so it cannot manage services. Services inside containers are a deliberate design choice, not a default.

### Exit status through the container

```bash
docker run --rm ubuntu:26.04 sh -c 'exit 7'
echo "exit=$?"
```

```text
exit=7
```

Line by line: the exit status of the container's main process becomes the exit status of `docker run`, provided `--rm` and no `-d`. That is what makes containers usable in scripts and CI: a failing command fails the pipeline.

### Cleaning up

```bash
docker ps -a
docker rm -f <name>
docker image prune -f
```

`docker ps` lists running containers, `-a` includes stopped ones. `docker rm -f` removes a container even if running. `docker image prune` removes unused images. Containers removed with `--rm` never appear in the list.

## Files and configuration

| Path | Purpose |
|---|---|
| `~/.docker/config.json` | Client configuration and registry credentials |
| `/var/lib/docker/` on the host | Images, layers and container state |
| `labs-environment/compose.yaml` | The course's two-distribution lab |
| `labs-environment/images/Dockerfile.debian` | Ubuntu 26.04 with the course's tools |

Field by field, for the `run` options you will use most:

| Field | Meaning | Typical value |
|---|---|---|
| Image reference | Repository, name and tag | `ubuntu:26.04` |
| Tag `latest` | Default when no tag is given | Avoid in teaching material; pin a version |
| Command | What runs as PID 1 | `bash`, a script, a server binary |
| Bind mount | Host path shared into the container | `$(pwd)/work:/work` |

## Guided walkthrough

1. Confirm the client and daemon are both available.

   ```bash
   docker version
   ```

   Expect a client block and a server block. A missing server block means the daemon is not running.

2. Run three distributions and read their identity files.

   ```bash
   docker run --rm ubuntu:26.04 cat /etc/os-release | head -2
   docker run --rm rockylinux/rockylinux:10 cat /etc/redhat-release
   docker run --rm kalilinux/kali-rolling grep PRETTY_NAME /etc/os-release
   ```

3. Enter a shell and look around. Notice that `ps -ef` shows only your own processes.

   ```bash
   docker run --rm -it ubuntu:26.04 bash
   ```

4. Create a file inside the container, exit, and prove it is gone.

   ```bash
   touch /tmp/inside && ls /tmp
   exit
   ```

5. Now pass a directory in from the host, so work survives the container.

   ```bash
   mkdir -p ~/lab/shared && docker run --rm -v ~/lab/shared:/work ubuntu:26.04 sh -c 'echo hello > /work/from-container'
   cat ~/lab/shared/from-container
   ```

6. Confirm the exit status passes through.

   ```bash
   docker run --rm ubuntu:26.04 sh -c 'exit 3'; echo "status=$?"
   ```

7. List what is left behind and remove it.

   ```bash
   docker ps -a
   docker system df
   ```

## Common mistakes

### `Cannot connect to the Docker daemon`

Cause: the daemon is not running, or your user is not in the `docker` group on Linux.

Fix: start the service (`sudo systemctl start docker`) or start Docker Desktop on Windows and macOS. On Linux, `sudo usermod -aG docker $USER` then log out and back in. Note that membership of `docker` is effectively root access; treat it that way.

### `Unable to find image ... locally` followed by a long pull

Cause: the image is not cached. This is normal on first use.

Fix: none needed, but in CI pin the tag and cache the layer.

### Data disappears when the container stops

Cause: the container's writable layer is removed with `--rm`, and is not shared with the host either way.

Fix: bind mount a host directory, or use a named volume. Anything you care about lives outside the container.

### A service started in a container is not reachable

Cause: ports are not published, or the service binds to `127.0.0.1` inside the container's network namespace.

Fix: publish with `-p 8080:80` and make the service listen on `0.0.0.0` inside the container.

## Security notes

- Membership of the `docker` group grants root-equivalent control of the host. Do not add users casually.
- Only run images you trust, and prefer official images with pinned tags. An image can contain anything its author chose.
- Containers are not a security boundary equivalent to a virtual machine; they share the host kernel. Do not run untrusted code in one and assume the host is safe.
- Do not put secrets in image layers or in `docker run` arguments that appear in shell history.
- In this course, containers are for command and text practice. Anything offensive belongs in an isolated virtual machine with written authorisation.

## Who uses this

- System administrators: test a package or a script across distributions in minutes.
- DevOps engineers: the build, ship and run model of nearly every modern pipeline.
- Network engineers: containerlab builds network topologies from containers.
- Security practitioners: scanning and testing images is now a routine control.
- Support staff: reproduce an application environment without installing it on a laptop.

## Debian and RHEL differences

| Task | Debian-based image | RHEL-based image |
|---|---|---|
| Base image used here | `ubuntu:26.04` | `rockylinux/rockylinux:10` |
| Package manager inside | `apt` | `dnf` |
| Identity file | `/etc/os-release` | `/etc/os-release`, `/etc/redhat-release` |
| Typical PID 1 | Your command | Your command |

## Exercises

**Beginner.** Run the three distributions, record each `PRETTY_NAME`, and prove with `docker ps -a` that nothing was left behind.

**Intermediate.** Bind mount a directory, create three files in it from three different containers, and show them all on the host.

**Challenge.** Write a one-line command that fails with exit status 42 inside a container, and a shell snippet that turns that into a readable message. Then explain why the same test inside `sh -c 'exit 42'` is a valid CI check.

## Knowledge check

1. What is the difference between an image and a container?
2. What are namespaces and cgroups responsible for?
3. Why does `systemctl` fail in a base Ubuntu container?
4. Where does data live if you do not mount anything?
5. Why is membership of the `docker` group a privileged role?

## Summary and further reading

Containers are processes with namespaces and limits, started from layered images, with no kernel of their own. They are ideal for command and text practice across distributions, and unsuitable for boot, storage, kernel and service-management lessons. Pin tags, mount what you need to keep, and clean up.

- Docker overview: <https://docs.docker.com/get-started/docker-overview/>
- Docker run reference: <https://docs.docker.com/reference/cli/docker/container/run/>
- Podman documentation: <https://docs.podman.io/>

## Navigation

Previous: [WSL as a quick lab](07-wsl-as-a-quick-lab.md)
Next: [Module 01: Linux foundations](../01-linux-foundations/README.md) (lesson 00.09, Cloud instances and cost safety, follows when published)
Module: [Module 00 overview](README.md)
