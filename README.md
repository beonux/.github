<!-- SPDX-License-Identifier: MIT -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">Beonux</h1>

<p align="center">
  Keep your windows where you left them. Beonux brings a scrolling desktop and a read-only system together on Linux.
</p>

<p align="center">
  <a href="https://github.com/beonux/.github/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/.github/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/.github/tree/main"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-4349C8?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/.github"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/.github?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg?style=for-the-badge" alt="License: MIT" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/Python%203.11%2B-93450a.svg?style=for-the-badge&amp;logo=linux" alt="Python 3.11+" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="Beonux Shell on niri. Open the launcher and control centre, then switch from Dusk to Porcelain." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install)
- [Requirements](#requirements)
- [Quick Start](#quick-start)

**The Beonux ecosystem**

- [The Beonux ecosystem](#the-beonux-ecosystem)

**Desktop reference**

- [Capabilities at a glance](#capabilities-at-a-glance)
- [Ecosystem comparison](#ecosystem-comparison)
- [Benchmarks](#benchmarks)
- [Features](#features)
- [Configuration](#configuration)
- [Examples](#examples)

**Operational**

- [When not to use Beonux](#when-not-to-use-beonux)
- [Development](#development)
- [Security](#security)
- [Documentation](#documentation)
- [Stability guarantees](#stability-guarantees)
- [License](#license)

---

## Install

**First visit?** [Watch the desktop](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif) or [read the live USB guide](https://github.com/beonux/beonux-iso/tree/main). Version 0.0.1 is a source preview. The tour shows a running shell. A verified public ISO is still pending.

To work on the organisation profile, clone its sources.

```sh
git clone --branch feat/v0.0.1 https://github.com/beonux/.github.git beonux-profile
cd beonux-profile
```

---

## Requirements

Viewing the tour needs only a browser. To regenerate the profile locally, install Git, Make and Python 3.11 or later.

---

## Quick Start

```sh
make check
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [the local preview](http://127.0.0.1:8000/preview.html) and switch your system appearance. Press Ctrl+C to stop the server.

---

## The Beonux ecosystem

Start with the [Beonux website](https://beonux.github.io/) for a desktop tour, or read the [live USB guide](https://github.com/beonux/beonux-iso/blob/main/docs/LIVE-ISO.md) to try it on your hardware.

| Area | Repository | What you’ll find |
| --- | --- | --- |
| Discover | [beonux.github.io](https://github.com/beonux/beonux.github.io) | Explore the website and see how the desktop works. |
| Discover | [beonux-wiki](https://github.com/beonux/beonux-wiki) | Read the handbook, from the first boot to troubleshooting. |
| Install | [beonux-iso](https://github.com/beonux/beonux-iso) | Build live USB media and try the desktop. |
| Install | [beonux-core](https://github.com/beonux/beonux-core) | Inspect the CachyOS image, CPU profiles and verified system files. |
| Install | [beonux-calamares](https://github.com/beonux/beonux-calamares) | Find the configuration and themes for the graphical installer. |
| Desktop | [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | See the Beonux boot splash. |
| Desktop | [beonux-shell](https://github.com/beonux/beonux-shell) | Explore the panel, launcher and controls for the niri desktop. |
| Desktop | [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | Follow the scrolling window manager: a Mac app today, and the start of our own for Beonux. |
| Desktop | [beonux-icons](https://github.com/beonux/beonux-icons) | Browse the icons for the Dusk and Porcelain themes. |
| Desktop | [beonux-fonts](https://github.com/beonux/beonux-fonts) | Get Beonux Sans, its terminal cut and the language fonts. |
| Desktop | [beonux-settings](https://github.com/beonux/beonux-settings) | Find the default shortcuts, terminal settings and session configuration. |
| Desktop | [beonux-ai](https://github.com/beonux/beonux-ai) | Meet the offline assistant, which is off until you turn it on. |
| System | [beonux-decisions](https://github.com/beonux/beonux-decisions) | Read the yes-or-no rules for updates and rollback, and their proofs. |
| Maintenance | [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Check for an update, try it once and choose which system to keep. |
| Maintenance | [beonux-recovery](https://github.com/beonux/beonux-recovery) | Inspect the EFI recovery tools for boot slots and Btrfs snapshots. |
| Project | [beonux-press](https://github.com/beonux/beonux-press) | Find screenshots, artwork and notes for reviewers. |
| Project | [.github](https://github.com/beonux/.github) | Visit the organization profile and find the community guidelines. |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| System image | Choose a CPU profile and inspect the protected system files | Build recipe |
| Live USB | Try the desktop before choosing a disk | Preview |
| Updates | Check the running version and the next boot | Integration testing |
| Desktop | Find an app or switch between Dusk and Porcelain | Recorded on niri |
| Icons | Recognise the same controls in either palette | Separate artwork licence |
| First login | Start with familiar shortcuts and keep your own changes | Default files |

---

## Ecosystem comparison

| Project | Start here for | What you get | What you need |
| :--- | :---: | :---: | :---: |
| Beonux Shell | Seeing the desktop | A working interface | A browser for the tour |
| Live ISO | Evaluating a machine | A bootable environment when built | A test machine or VM |
| Source image | Auditing the core | An image recipe | A Linux build host |

See [the comparison](docs/COMPARISON.md) for the evidence and limits.

---

## Benchmarks

| Scenario | Result | Environment |
| :--- | ---: | :--- |
| USB boot to a usable desktop | 60-second target, unmeasured | Record hardware, firmware and USB model |

See [how to measure it](docs/BENCHMARKS.md).

---

## Features

### One core. Your files stay yours.

Beonux builds on Arch Linux with the CachyOS kernel and CPU-specific packages. The system keeps `/usr` on read-only EROFS with dm-verity integrity checks. Btrfs keeps `/home` and `/var` writable. That split lets you add tools and keep your documents without editing the system image.

| Start with | Intended hardware | Check before booting |
| :--- | :--- | :--- |
| `x86-64-v3` | Compatible Intel and AMD PCs, including some Intel Macs | Check the full v3 instruction set, UEFI, Wi-Fi, keyboard and storage support. Apple silicon uses a different architecture. |
| `znver4` | AMD Zen 4 and Zen 5 | Check the processor model and firmware settings. |

These are the two starting points. The source also contains an x86-64-v4 profile and an optional NVIDIA configuration.

A/B recovery is a design goal for this preview. The boot entry allows three tries. The health service checks that the greeter service is active and that no units have failed before boot approval. A working desktop, two suitable slots and successful fallback still need a test on the target image. Keep a separate backup of your files.

### Give your windows room

Open a terminal with **Super + Enter** and your files with **Super + E**. Niri places Kitty and Yazi in neighbouring columns. Open another app and the strip extends sideways. Your first two windows keep their width. Move left with **Super + H**, right with **Super + L**, or take in the whole workspace with **Super + Tab**.

Use **Super + A** for the control centre. In **Settings → Appearance → Theme & colors**, choose Dusk for a dark room or Porcelain for daylight. Contrast, transparency and motion have separate switches.

### Keep the tools you like

Save a trusted AppImage in `~/Applications`. Check the publisher’s signature or checksum, give the file permission to run and open it. Apps that follow XDG conventions keep preferences in `~/.config` and data in `~/.local/share`. Each app decides which paths it uses. An AppImage runs with your permissions.

For development, the image recipe includes Distrobox and Podman. Create an Arch environment, then use pacman inside it. You can also review and build AUR packages there. The container shares your home directory by default. Treat its packages as software with access to your files.

### Post-quantum protection for SSH

When you connect to a compatible server, the SSH client prefers `mlkem768x25519-sha256`. It combines ML-KEM-768 with X25519 to help protect recorded sessions against future decryption. Older servers can negotiate a fallback, including a classical exchange. Check the negotiated algorithm on a real connection before relying on it. This policy covers SSH key exchange. It makes no promise about disk encryption, web traffic or every app.

[How OpenSSH handles post-quantum key agreement](https://www.openssh.com/pq.html)

---

## Configuration

Edit [profile.toml](profile.toml) for the organisation profile. [The generator](tools/build.py) produces the profile, adaptive artwork and local preview. This root README is the contributor guide.

---

## Examples

**For your first session**, try the [shell shortcuts](https://github.com/beonux/beonux-settings/tree/main). **For an image review**, follow the [core verification steps](https://github.com/beonux/beonux-core/tree/main#examples).

---

## When not to use Beonux

This repository generates the GitHub profile. It cannot install Linux. Use a disposable VM for installation and recovery experiments.

---

## Development

```sh
make check
```

Run `make check` twice and inspect `git diff`. A second build should leave the same output. For the USB target, use the procedure in the [ISO project](https://github.com/beonux/beonux-iso/tree/main/docs/BENCHMARKS.md).

---

## Security

The preview server binds to your own computer. Keep private files outside the served directory.

Use [.github security policy](SECURITY.md) for vulnerability reports. Keep sensitive findings out of public issues.

---

## Documentation

- [Organisation profile](profile/README.md)
- [Source of the text](profile.toml)
- [Press and review materials](https://github.com/beonux/beonux-press/tree/main)
- [Desktop tour and full-size screenshots](https://github.com/beonux/beonux-shell/tree/main#see-it-in-action)
- [Beonux organisation](https://github.com/beonux)

---

## Stability guarantees

Version 0.0.1 describes a preview. The website, release images and configuration may change independently.

---

## License

The [MIT licence](LICENSE) covers this repository’s original work. The [Beonux Icons licence](https://github.com/beonux/beonux-icons/blob/main/LICENSE) sets separate terms for artwork. Third-party assets retain their own notices.
