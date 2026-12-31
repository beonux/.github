<!-- SPDX-License-Identifier: MIT OR Apache-2.0 -->

<p align="center">
  <img src="https://cloudcdn.pro/beonux-icons/v1/logos/beonux-icons.svg" alt="Beonux b logo" width="128" />
</p>

<h1 align="center">Beonux</h1>

<p align="center">
  Keep your windows where you left them. Beonux brings a scrolling desktop and a read-only system together on Linux.
</p>

<p align="center">
  <a href="https://github.com/beonux/.github/actions"><img src="https://img.shields.io/github/actions/workflow/status/beonux/.github/ci.yml?event=pull_request&amp;style=for-the-badge&amp;logo=github" alt="Build" height="28" /></a>
  <a href="https://github.com/beonux/.github"><img src="https://img.shields.io/badge/source-v0.0.1-fc8d62?style=for-the-badge&amp;logo=github" alt="Source v0.0.1" height="28" /></a>
  <a href="DEVELOPMENT.md"><img src="https://img.shields.io/badge/docs-guide-393D8F?style=for-the-badge&amp;labelColor=555555&amp;logo=readthedocs" alt="Docs" height="28" /></a>
  <a href="https://scorecard.dev/viewer/?uri=github.com/beonux/.github"><img src="https://img.shields.io/ossf-scorecard/github.com/beonux/.github?style=for-the-badge&amp;label=OpenSSF%20Scorecard&amp;logo=openssf" alt="OpenSSF Scorecard" height="28" /></a>
  <a href="https://www.bestpractices.dev/projects/19081"><img src="https://img.shields.io/cii/percentage/19081?style=for-the-badge&amp;label=OpenSSF%20Best%20Practices&amp;logo=openssf" alt="OpenSSF Best Practices" height="28" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT%20OR%20Apache--2.0-blue.svg?style=for-the-badge" alt="License: MIT OR Apache-2.0" height="28" /></a>
  <a href="#requirements"><img src="https://img.shields.io/badge/Python%203.12%2B-93450a.svg?style=for-the-badge&amp;logo=linux" alt="Python 3.12+" height="28" /></a>
</p>

<p align="center">
  <img src="https://cloudcdn.pro/beonux-shell/v1/images/demo-1200-0.0.1.webp" alt="The Beonux desktop: the launcher and the control centre open, then the look changes from dark to light. Recorded before Beonux had its own window manager." width="100%" />
</p>

---

## Contents

**Getting started**

- [Install](#install): see the desktop, or clone the profile
- [Requirements](#requirements): the tools that build the profile
- [Quick Start](#quick-start): build the profile and look at it

**The Beonux ecosystem**

- [The Beonux ecosystem](#the-beonux-ecosystem): every Beonux repository and what it is for

**Desktop reference**

- [Capabilities at a glance](#capabilities-at-a-glance): what exists today
- [Ecosystem comparison](#ecosystem-comparison): where to start
- [Benchmarks](#benchmarks): what is not measured yet
- [Features](#features): the system, the windows, the apps and SSH
- [Configuration](#configuration): where to change the profile
- [Examples](#examples): two first steps

**Operational**

- [When not to use Beonux](#when-not-to-use-beonux): limits
- [Development](#development): the one command to run
- [Security](#security): how to report a problem
- [Documentation](#documentation): the profile and its sources
- [Stability guarantees](#stability-guarantees): what may still change
- [License](#license)

---

## Install

**First visit?** [Watch the desktop](https://cloudcdn.pro/beonux-shell/v1/images/demo-0.0.1.gif) or [read the live USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md). Version 0.0.1 is a source preview. The tour shows a running shell. A verified public ISO is still pending.

To work on the organisation profile, clone its sources.

```sh
git clone https://github.com/beonux/.github.git beonux-profile
cd beonux-profile
```

---

## Requirements

Viewing the tour needs only a browser. To regenerate the profile locally, install Git, Make and Python 3.12 or later.

---

## Quick Start

```sh
make check
```

This writes the [profile page](profile/README.md) again and checks every name, every number and every link between our files. It does not ask other websites.

---

## The Beonux ecosystem

Start with the [Beonux website](https://beonux.com/) for a tour of the desktop, or read the [USB guide](https://github.com/beonux/beonux-core/blob/main/docs/LIVE-ISO.md) to try it on your computer.

| Component | Purpose | Use case |
| :--- | :--- | :--- |
| [beonux.github.io](https://github.com/beonux/beonux.github.io) | The website, beonux.com. | Discover |
| [beonux-wiki](https://github.com/beonux/beonux-wiki) | The handbook, from the first start to troubleshooting. | Discover |
| [beonux-typography](https://github.com/beonux/beonux-typography) | How Beonux uses type, as a website in English and French. | Discover |
| [beonux-core](https://github.com/beonux/beonux-core) | The system image, its installer and its image tests. | Install |
| [beonux-mac](https://github.com/beonux/beonux-mac) | A Mac app that puts Beonux beside macOS. In preparation. | Install |
| [beonux-iso](https://github.com/beonux/beonux-iso) | The earlier builder of a live USB key. Archived: beonux-core does this now. | Install |
| [beonux-calamares](https://github.com/beonux/beonux-calamares) | The earlier graphical installer. Archived: beonux-core does this now. | Install |
| [beonux-shell](https://github.com/beonux/beonux-shell) | The top bar, dock, launcher, control centre and lock screen. | Desktop |
| [beonux-makiniri](https://github.com/beonux/beonux-makiniri) | The window manager of Beonux, and a Mac app with the same layout. | Desktop |
| [beonux-settings](https://github.com/beonux/beonux-settings) | System Settings, one app for every setting. | Desktop |
| [beonux-ai](https://github.com/beonux/beonux-ai) | The offline assistant, off until you turn it on. | Desktop |
| [beonux-fonts](https://github.com/beonux/beonux-fonts) | Beonux Sans, its terminal cut, and fonts for other languages. | Desktop |
| [beonux-icons](https://github.com/beonux/beonux-icons) | The icons, for light and dark. | Desktop |
| [beonux-wallpapers](https://github.com/beonux/beonux-wallpapers) | The wallpapers, each for light and dark. | Desktop |
| [beonux-plymouth](https://github.com/beonux/beonux-plymouth) | The picture while the computer starts. | Desktop |
| [beonux-common](https://github.com/beonux/beonux-common) | The code that the Beonux apps share. In preparation. | Apps |
| [beonux-preview](https://github.com/beonux/beonux-preview) | Pictures and PDF files. In preparation. | Apps |
| [beonux-video](https://github.com/beonux/beonux-video) | Video Player. In preparation. | Apps |
| [beonux-music](https://github.com/beonux/beonux-music) | Audio Player. In preparation. | Apps |
| [beonux-terminal](https://github.com/beonux/beonux-terminal) | Terminal, for people who type commands. In preparation. | Apps |
| [beonux-calculator](https://github.com/beonux/beonux-calculator) | Calculator, with exact fractions, units and a list of sums. In preparation. | Apps |
| [beonux-calendar](https://github.com/beonux/beonux-calendar) | Calendar, kept in one file on the computer. In preparation. | Apps |
| [beonux-clock](https://github.com/beonux/beonux-clock) | Clock: world times, alarms, a stopwatch and timers. In preparation. | Apps |
| [beonux-qr](https://github.com/beonux/beonux-qr) | QR codes, as a Rust library. | System |
| [beonux-passkey](https://github.com/beonux/beonux-passkey) | Passkeys kept on the computer. In preparation. | System |
| [beonux-inventory](https://github.com/beonux/beonux-inventory) | Search everything that Beonux is made of. | System |
| [beonux-decisions](https://github.com/beonux/beonux-decisions) | The rules for updates and for going back, with their proofs. | System |
| [beonux-upgrade](https://github.com/beonux/beonux-upgrade) | Updates: look for one, try it, keep it or go back. | Maintenance |
| [beonux-recovery](https://github.com/beonux/beonux-recovery) | Tools that repair a computer that does not start. | Maintenance |
| [beonux-press](https://github.com/beonux/beonux-press) | Pictures, artwork and facts for reviewers. | Project |
| [beonux-i18n](https://github.com/beonux/beonux-i18n) | The words of every translation, their style rules and one check. | Project |
| [.github](https://github.com/beonux/.github) | The page of the organisation and the rules of the community. | Project |

---

## Capabilities at a glance

| Area | Capability | Status |
| :--- | :--- | :--- |
| System image | Choose a CPU profile and inspect the protected system files | Build recipe |
| Live USB | Try the desktop before choosing a disk | Preview |
| Updates | Check the running version and the next boot | Integration testing |
| Desktop | Find an app or switch between Dusk and Porcelain | Recorded before Beonux had its own window manager |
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

Open a terminal with **Super + Enter** and your files with **Super + Alt + E**. They open side by side. Open another app and the row grows sideways. Your first two windows keep their width. Go along the row with **Super + Alt + Left** and **Super + Alt + Right**, or see everything with **Super + Tab**. Super is the key with a logo beside Alt. On a Mac keyboard it is Command.

Use **Super + Alt + Space** for the control centre. In **Settings → Appearance → Theme & colors**, choose Dusk for a dark room or Porcelain for daylight. Contrast, transparency and motion have separate switches.

### Keep the tools you like

Save a trusted AppImage in `~/Applications`. Check the publisher’s signature or checksum, give the file permission to run and open it. Apps that follow XDG conventions keep preferences in `~/.config` and data in `~/.local/share`. Each app decides which paths it uses. An AppImage runs with your permissions.

For development, the image recipe includes Distrobox and Podman. Create an Arch environment, then use pacman inside it. You can also review and build AUR packages there. The container shares your home directory by default. Treat its packages as software with access to your files.

### Post-quantum protection for SSH

When you connect to a compatible server, the SSH client prefers `mlkem768x25519-sha256`. It combines ML-KEM-768 with X25519 to help protect recorded sessions against future decryption. Older servers can negotiate a fallback, including a classical exchange. Check the negotiated algorithm on a real connection before relying on it. This policy covers SSH key exchange. It makes no promise about disk encryption, web traffic or every app.

[How OpenSSH handles post-quantum key agreement](https://www.openssh.com/pq.html)

---

## Configuration

Edit [profile.toml](profile.toml) for the organisation profile. [The generator](tools/build.py) writes the profile page from it. This root README is the contributor guide.

---

## Examples

**For your first session**, try the shortcuts above. **For an image review**, follow the [core verification steps](https://github.com/beonux/beonux-core/tree/main#examples).

---

## When not to use Beonux

This repository generates the GitHub profile. It cannot install Linux. Use a disposable VM for installation and recovery experiments.

---

## Development

```sh
make check
```

Run `make check` twice and inspect `git diff`. A second build should leave the same output. For the USB target, see [how to measure it](docs/BENCHMARKS.md).

---

## Security

The checks run on your own computer. They read the files of this repository and send nothing.

Three fuzz targets send made-up checksum lists, languages, reports, pages and code to our scripts on each pull request, with ClusterFuzzLite. Their first inputs are in `fuzz/corpus/`, and `make test` plays them again.

Use [.github security policy](SECURITY.md) for vulnerability reports. Keep sensitive findings out of public issues.

---

## Documentation

- [Organisation profile](profile/README.md)
- [Source of the text](profile.toml)
- [Press and review materials](https://github.com/beonux/beonux-press/tree/main)
- [Desktop tour and full-size screenshots](https://github.com/beonux/beonux-shell/tree/main#see-it-in-action)
- [Beonux organisation](https://github.com/beonux)
- [What comes from other people](docs/DEPENDENCIES.md)
- [Check who signed it](docs/VERIFYING.md)
- [Decisions](docs/adr/README.md)

---

## Stability guarantees

Version 0.0.1 describes a preview. The website, release images and configuration may change independently.

---

## License

Our own work in this repository is under [MIT or Apache-2.0](LICENSE), at your option. The [Beonux Icons licence](https://github.com/beonux/beonux-icons/blob/main/LICENSE) sets the terms of the artwork. Work by others keeps its own notice.
