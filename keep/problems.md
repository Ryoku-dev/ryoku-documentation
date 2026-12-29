---
title: "Common problems"
description: "What to try when sound, login, updates or the desktop go wrong."
---

Start with `ryoku doctor`. It fixes many of these. See [Doctor](doctor.md).

If you cannot reach the desktop, press `Ctrl + Alt + F3`, log in and run it there.

## No sound

Press `Super + Shift + A` to restart the sound system. If there is still no sound, run `ryoku doctor`. Check the output device under [Sound](../settings/sound.md).

## Black screen after login

1. On a text console, run `ryoku doctor`.
2. If it started after an update, [go back](go-back.md).
3. With NVIDIA, add `nomodeset` to the boot entry for one start, then run `ryoku doctor`.

## Login loop, back at the login screen

With NVIDIA this can mean the driver did not build for your kernel. Run `ryoku doctor` on a text console. It rebuilds the start files, and goes back to the free driver when no kernel has an NVIDIA one.

## Update stops or fails

Read `~/.local/state/ryoku/update-log.txt`, or run `ryoku update -v`.

If it says a release is still being built, run `ryoku update --wait`. A lock left by a crashed pacman is removed by `ryoku doctor`.

## Failed to synchronize, or cannot reach repo.ryoku.dev

Check your internet connection. Some networks block the address. Run:

```bash
getent hosts repo.ryoku.dev
```

A private address such as `192.168.x.x` or `127.x.x.x` means your network's DNS is blocking it. Use a VPN or an encrypted DNS server.

## Signature or keyring errors

Check that the date and time are right. Then run `ryoku doctor`. On Void, if it says `ryoku-keyring` is missing:

```bash
sudo xbps-install -S ryoku-keyring
```

## Update to 2.1.1 waits forever on Void

This is for Void with Umbriel or the CachyOS kernel. UniversalRepository, where these come from, has a new signing key, and the update waits for an answer you cannot see. Stop it, then run:

```bash
sudo xbps-install -S
```

It shows the new key. Compare it with the one in the [2.1.1 release notes](https://github.com/Ryoku-dev/ryoku/releases/tag/v2.1.1), under Updates. If it is the same, accept it and run `ryoku update` again. If not, type `n` and [ask for help](help.md).

## Subshell does not start

Run `ryoku doctor`. It checks that the subshell and its parts are installed. Then run `ryoku reload`. You can pick another one in Settings, see [Install and switch](../subshells/use.md).

## Wallpaper is gone

Run `ryoku doctor`, which checks the wallpaper service. Then press `Super + W` and pick one again.

## Bluetooth headset sounds bad in calls

When an app uses the headset's microphone, sound turns mono and poorer. To keep stereo, open **Settings**, **Bluetooth**, and turn off **Switch headsets to call mode for the mic**, or run:

```bash
ryoku-bt-audio mic off
```

The headset microphone is then not offered to apps. Use another microphone.

## Bluetooth headphones keep disconnecting

Update and restart. Ryoku turns off the USB power saving that causes this.

## Apps take 25 seconds to open

An old desktop portal setting is usually the cause. Run `ryoku doctor`, then log out and in.

## Screen sharing does not work

Run `ryoku doctor`. It checks the portal settings and session. Then log out and in.

## Shortcuts do nothing in one app

On niri and Umbriel, `Super + Shift + Escape` passes every shortcut to the app in front. Press it again to get them back. Hyprland cannot do this: close the app, or turn off in its own settings that it catches shortcuts.

## Only 2.4 GHz Wi-Fi shows

Run `ryoku doctor`. It sets your Wi-Fi country.

## A game freezes when you switch workspace

Turn on **Game mode** in quick settings before you play. See [Gaming and kernels](gaming.md).

## Still stuck

See [Get help](help.md).
