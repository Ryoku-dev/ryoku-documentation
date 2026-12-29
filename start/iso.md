---
title: "From ISO"
description: "Download, check, write to a USB stick, boot and answer the installer."
---

This is a fresh install. The installer can erase a whole disk, so copy anything you care about somewhere else first.

There are two kinds of ISO:

- **The online installer** is one small image for Arch Linux, CachyOS, Void Linux and NixOS. You pick one, and it downloads the newest packages. It needs internet during the install.
- **The offline images** are bigger, one each for Arch Linux, CachyOS, Void Linux and NixOS. The packages are on the stick, so you can install without internet. Extra apps you pick may still need it.

Not sure which system to pick? See [Editions](editions.md).

## Before

- A 64-bit computer (x86_64) with at least 4 GB of memory, 8 GB recommended, and a disk of more than 32 GB. A disk sold as 32 GB is too small. For NixOS, 8 GB of memory and 64 GB of disk.
- Arch, CachyOS and the offline NixOS image need UEFI. The Void ISO boots on BIOS or UEFI.
- NixOS always takes the whole disk and erases it. Its installer has no disk encryption, no **Layout** page and fewer apps to choose from.
- Turn Secure Boot off in the firmware settings while you install.
- A USB stick you can erase.

Keeping Windows on the same machine? Read [Hardware and Windows](hardware.md) first.

## Download

Get the ISO from [ryoku.dev](https://ryoku.dev).

## Verify

This checks that the file is the one Ryoku made. Follow the steps at [ryoku.dev/verify](https://ryoku.dev/verify). If a check fails, do not use the file. Delete it and download it again.

## Write the stick

The stick will be erased.

On Windows, use Rufus and choose DD mode.

On Linux, run `lsblk` to find the name of your stick. Then run this, with your file name in place of `ryoku.iso` and your stick in place of `/dev/sdX`:

```bash
sudo dd if=ryoku.iso of=/dev/sdX bs=4M status=progress oflag=sync
```

Check the name twice. `dd` overwrites whatever disk you give it.

Ventoy works too. If the ISO does not start from it, start it again in Ventoy's GRUB2 mode (`Ctrl + R` in its menu), or write the stick as above.

## Boot

Plug the stick in and restart. Open the boot menu (often F12, F9 or Esc) and pick the stick. The default entry starts the graphical installer.

The boot menu also has:

- **Ryoku installer (text)**, the same installer as text.
- A **safe graphics** entry, for a black or garbled screen.
- A **copy to RAM** entry, for a slow USB stick.

On the Void image these entries end in **(text)**, **(graphics disabled)** and **(RAM)**.

## Answer the installer

Nothing is written to your disk until you hold the last button. The pages come in this order.

1. **Welcome**: pick your language.
2. **Keyboard**: pick a layout and type to test it.
3. **Check**: optional. It reads the stick again and finds read errors.
4. **Network**: the online installer needs a connection. The offline images work without one.
5. **System**: online installer only. Choose the distribution and kernel.
6. **Hardware**: check the graphics profile. The installer picks one for you. On a laptop with two graphics cards, keep the recommended mode unless you know you want another.
7. **Disk**: see below.
8. **Desktop**: the window manager. Hyprland, niri or Umbriel, depending on the edition. If you do not know, keep the first one.
9. **Apps**: browser (Firefox, Chromium, Zen or none), login shell (Fish, Zsh or Bash), file manager (Files, Dolphin or Thunar) and extra apps. You can change these later. On NixOS you choose the browser, Firefox or Chromium.
10. **Account**: your name, username, computer name, password and time zone.
11. **People**: optional. More accounts, and whether `root` gets its own password. Locked `root` with `sudo` is the default. The NixOS installer does not have this page.
12. **Review**: read every choice, then **Hold to install Ryoku**.

## Disk

Pick the disk, then how to use it:

- The **whole disk** erases everything on it. You confirm by holding the erase button.
- **Alongside** keeps what is on the disk and uses free space. It needs a GPT disk, UEFI and enough free space. The graphical installer does not shrink partitions. See [Hardware and Windows](hardware.md).

Under **Layout** you can change the boot partition size, swap, snapshots, a separate home and a backups volume. The disk is formatted as Btrfs.

- **Encrypt the disk** asks for a passphrase at every start. It needs at least 8 characters. If you forget it, your files are lost.
- **Prepare Secure Boot** (Arch and CachyOS, whole disk) signs the boot files. See [Secure Boot](../keep/secure-boot.md).

NixOS has neither of these two. There you type the disk's path, such as `/dev/nvme0n1`, to confirm that it will be erased.

## First start

When it says **Ryoku is installed**, take the stick out and choose **Restart**. If you encrypted the disk, type the passphrase. Then log in.

Next: [the first hour](first-hour.md).
