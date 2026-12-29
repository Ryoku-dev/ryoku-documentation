---
title: "SparkFrost"
description: "A frosted bar, launcher and sound mixer that move."
made: true
stable: "not yet"
unstable: "0.67.4"
maker: "BRSDaniel2"
licence: "GPL-3.0-only"
source: "https://github.com/Ryoku-dev/ryostore/tree/unstable-dev/subshells/sparkfrost"
---

> **Unstable** Only people on the unstable track see SparkFrost for now.

![The SparkFrost subshell](../images/subshells/sparkfrost.webp)

A top bar and menus of ice, gold and starlight. The bar comes in four styles, with a landscape that follows the hour, the season and the weather, or waves that follow your music. Around it: a launcher with your games, a control center, a mixer with a volume and an output for each program, an equalizer, and a profile with your own frames, tags and banner. One click turns it all into the Ryoku edition: bone lines on black and a red sun. By night, by day, in your own shade or by the wallpaper. Over a hundred settings, in English, Romanian and Japanese. It rests when nobody looks.

## What it brings

- A bar
- An app launcher
- A window and workspace overview
- A power menu
- A wallpaper picker
- A lock screen

## Install

Open Ryostore, find SparkFrost and press **Install**. Then open **Settings**, **Desktop**, **Subshells** and press **Use** on it.

In a terminal:

```bash
ryostore install subshells sparkfrost
```

```bash
ryoku-shell shells apply sparkfrost
```

## What it can reach

- **Commands**: Reads the state of the computer (nmcli, sensors, nvidia-smi, lsblk) and does what you press: opens programs, moves a program's sound to another output (pw-metadata), locks or powers off, opens Ryoku's own Updates page, asks Ryogami over its local socket for your wallpapers and puts up the one you pick, has ffmpeg and the wallpaper engine Ryoku uses (skwd-wall-vk) make small copies of them once, in the background. Once after an install or an update it draws its effects unseen for some seconds, so the graphics driver has them ready.
- **Network**: The weather of the city you set, at first the one your time zone is named after (Open-Meteo). The cover of what you play and of your Steam games when none is on disk. The speed test (Cloudflare) and a web search only when you start them. The words of the song, only while the sound panel or the lyrics line shows them: its title and artist go to lrclib.net (from a browser only what looks like a song; for a video it does not know, the captions come from YouTube with yt-dlp, or a small copy of the video is read on your computer and deleted); one switch turns it off. No account, no telemetry.
- **Settings**: Reads the launcher choices you made in Ryoku (~/.config/ryoku/launcher.json), so its own launcher follows them, and the colours and brightness of the wallpaper Ryoku measured (~/.cache/ryoku). It never writes there.
- **Clipboard**: Copies the result of a sum when you pick it in the launcher. Only if you turn on Copied things, it reads each text and picture you copy and lists them in the launcher, so you can copy them again. They stay in the shell's memory, are never saved or sent, and are gone when it stops or you turn it off; what a password manager marks as secret is skipped. Off at first.
- **Cache**: Keeps covers, still pictures of animated banners, of each wallpaper a small picture, an ink drawing and, if it moves, a few seconds of film made from it, and the lyrics found in ~/.cache/sparkfrost, so they are fetched once.
- **Microphone**: Shows and changes the volume of your microphones and which one is the default. The mixer's meter reads the level while it is open. Nothing is recorded.
- **Notifications**: Shows Ryoku's notifications in the control center and clears them when you ask.
- **Files**: Lists your picture folders while you choose a portrait, a banner or a program's picture, and reads the game launchers' libraries to show your games. Only if you turn on sharp covers, it looks up the title that plays in the browser's history. Keeps copies of its own settings, and writes or reads a settings file in your home folder when you press Export or Import. Among the tag settings, Save writes your tags to a file in your home folder; Load looks for such files (sparkfrost-tags-*.json) there, in Downloads and in Documents, and reads the one you pick or type.
- **Screen**: Shows a small picture of each open window on the page of all windows (SUPER + Tab). The pictures stay in memory while the page is open and are never saved or sent.

## More

- [Its page in the Store's source](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/subshells/sparkfrost/README.md)
