---
title: "Ryotunes"
description: "The music player: YouTube Music, Spotify, SoundCloud, TIDAL, internet radio and the music on your disk."
stable: "2.13.71"
unstable: "2.13.71"
maker: "Ryoku, started from LiMusic by SimoHypers"
licence: "GPL-3.0"
source: "[Ryoku-dev/ryotunes](https://github.com/Ryoku-dev/ryotunes)"
---

Ryotunes plays music from streaming services, internet radio and your own folders in one window. It plays sound only, not video, and takes its look from the style and colours of your desktop.

![Ryotunes playing a song from local files, with the large album cover on the left and the queue of next songs on the right](../images/apps/ryotunes.webp)

## Get it

Press `Super + J`. If nothing opens, go to **Settings**, **Apps**, **Ryoku apps** and press **Install** beside Ryotunes. The installers for Arch Linux, CachyOS and Void Linux put it there unless you leave it out.

## First use

1. Open Ryotunes and press `Ctrl + ,` for its settings.
2. Under **Account**, sign in to the services you use. **Sign in with Google** is for YouTube Music. Spotify and TIDAL have their own **Sign in** buttons. A sign-in happens in your web browser.
3. SoundCloud needs no account. Its public songs play for everyone.
4. For your own files, open **Library**, **Local** and press **Add folder**.
5. Press `Ctrl + K`, type a song or an artist, and play it.

Spotify plays only with Spotify Premium.

## Library and playlists

**Library** has the tabs **Playlists**, **Songs**, **Albums**, **Artists** and **Local**. **New playlist** makes one and **Import playlist** reads one in: M3U and M3U8 files for music on your disk, JSON for online lists. If you sign in to TIDAL, your liked songs, playlists, albums and artists there show in the library.

**Rescan** reads your watched folders again. **Exclude** hides a folder inside one of them without deleting anything.

## Queue, lyrics and listening together

The side panel has the tabs **Queue**, **Lyrics** and **Together**. Drag a row in the queue to move it. The menu of a song in the queue also has **Stop queue here** and **Clear queue from here**. **Autoplay** in the settings carries on with related music when the queue ends.

**Together** plays the same music for several people. One person presses **Create room** and sends the invite; the others paste it and press **Join**. The host approves who comes in.

## Radio

**Radio** lists live stations from around the world. Point at a station and choose the heart to keep it under **Favourites**.

## Sound

**Sound** in the player bar has bass, width, reverb, tempo and pitch. **Equalizer** has presets and can import a headphone profile in the AutoEQ or Equalizer APO format.

## Downloads

Choose **Download** on a song, an album or a playlist. Saved songs play from their files without a connection. They go to a `Ryotunes` folder in your Music folder, and **Downloads** in the settings changes the place and the format.

## Sharing and your week

**Share**, in **Now playing** or a song's menu, makes a card of the song as a video, a GIF or a picture, saved to `Pictures/Ryotunes` and copied. **Collection** keeps the cards you made.

**Recap** shows your week in music. It is counted on your PC and not uploaded.

## Closing and the small player

With **Close to tray** on, as it is at first, closing the window leaves the music playing. **Quit** in the tray icon stops Ryotunes. The **Mini player** button makes a small window. Your media keys work with it.

In **Integrations** you can connect Last.fm and show what you play on Discord.

## Keys

| Keys | What it does |
|---|---|
| `Super + J` | Open Ryotunes |
| `Ctrl + K` or `/` | Search |
| `Space` | Play or pause |
| `Ctrl + Left`, `Ctrl + Right` | Previous, next |
| `Alt + Left`, `Alt + Right` | Back, forward |
| `Ctrl + F` | Filter this page |
| `Ctrl + L` | Like the song that plays |
| `Ctrl + B` | Show or hide the sidebar |
| `F11` | Full screen |
| `Ctrl + Q` | Close the window |

## Files

Your library data is in `~/.local/share/dev.ryoku.ryotunes`, and your settings and state in `~/.config/ryotunes` and `~/.local/state/ryotunes`. Saved streams are kept in `~/.cache/dev.ryoku.ryotunes`.

## Update and remove

`ryoku update` updates Ryotunes. In **Settings**, **Apps**, **Ryoku apps** you can **Turn off** or **Remove** it. A removed app stays removed after updates.

## When something is wrong

- **Songs stop loading.** In **Data and storage**, press **Force clear caches**.
- **You are signed out.** Sign in again under **Account**.
- **Spotify says it needs a break.** Wait a minute, then press play.
- **You want to report a problem.** Run `ryotunes-diagnostics` and see [get help](../keep/help.md).

## Who made it

Started from [LiMusic](https://github.com/SimoHypers/limusic) by SimoHypers, developed by Ryoku. Thank you, SimoHypers.
