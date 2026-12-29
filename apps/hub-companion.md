---
title: "Ryoku Hub Companion"
description: "The Android app that works with your Ryoku PC: files, clipboard, music, screen mirroring and Ryoni."
stable: "0.34.8"
unstable: "0.34.8"
maker: "Ryoku"
source: "[Ryoku-dev/ryoku-hub-companion](https://github.com/Ryoku-dev/ryoku-hub-companion)"
---

Ryoku Hub is an app for your Android phone that connects to your Ryoku PC. It sends files both ways, shares the clipboard, controls music and can show one screen on the other.

It needs Android 10 or later. There is no iPhone app. You get it from GitHub and not from an app store. The project calls it an Android preview.

## Get it

1. On the PC, press `Super + K` and open **Phone**.
2. Press **Get Android app** and scan the code with your phone's camera.
3. On the GitHub page, under **Assets**, tap the `.apk` file and install it. Android asks you to allow installs from your browser.

You can also download it from [the releases page](https://github.com/Ryoku-dev/ryoku-hub-companion/releases).

## Pair your phone

1. Put the phone and the PC on the same network, or on the same Tailscale network.
2. In **Phone** on the PC, press **Start sharing**.
3. Open Ryoku Hub on the phone and scan the pairing code. The code expires, so make a new one if needed.

> **Careful** Pair only your own phone. A new phone may do nearly everything from the start: read and replace your clipboard, send and receive files, click and type on the PC, start and stop downloads, and open Ryoni, where a chat with full access can run commands. Turn off what you do not want under **Access**. If you lose the phone, press **Unpair** on the PC at once.

## What you can do

- **Files.** On the phone, choose **Share**, then **Ryoku Hub**. From the PC, press **Send file**. A file can be up to 512 MiB.
- **Clipboard.** Copy on one, paste on the other.
- **Music.** Control [Ryotunes](ryotunes.md) on the PC. The app also has its own RyoTunes player, which works without pairing.
- **Mirror screen.** See the PC on the phone, or the phone on the PC. **Share desktop** must be on, and you choose the display each time.
- **Trackpad & keyboard.** Click and type on the PC from the phone, while the PC is unlocked.
- **Ryoni.** Open [Ryoni](ryoni.md) threads and bots and answer its questions.
- **Card.** Share your system card, or scan a friend's card into the collection on your PC.

## Phone to PC mirroring

To watch the phone's screen you need nothing more. Open **Mirror screen** on the PC and press **Ask phone to share**.

To control the phone from the PC you need Android's wireless debugging, and `scrcpy` with the Android Platform Tools on the PC. Press **Control phone with scrcpy**. The page says what is missing.

## Turn things off or unpair

Under **Access** you choose what your phones may do. **Mirror phone**, **Ryoni workspace** and **Ryoni approvals** are set for each phone. All other switches count for every paired phone.

> **Unstable** **Ryoni while locked**, also set for each phone, keeps Ryoni working from that phone while the PC is locked. It needs phone app 0.35.

**Stop sharing** only ends the screen mirroring. To close the connection for all phones, turn off **Connect Ryoku Hub** in Settings, **Phone**. **Unpair** removes a phone. To use it again, pair it from the phone.

## Update and remove

The app's **Settings**, **About** checks for signed updates from GitHub or a paired PC. Remove it like any Android app.

## Notifications from your phone

Ryoku Hub is not the same as **Phone link**, which shows your phone's notifications on the PC. Set that up in Settings, **Phone**.

## When something is wrong

- **The phone does not connect.** Put both on the same network and make a new code. A changed network needs a new code.
- **Sharing did not start.** Look at **Phone** in Settings.
- **Desktop mirroring ends.** It stops when you lock the PC.

## Who made it

The Ryoku team.
