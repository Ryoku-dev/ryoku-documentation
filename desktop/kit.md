---
title: Kit
description: The window for downloads, shortcuts, saved commands, your phone, developer tools, a typing test and more.
---

Kit is one large window in the middle of the screen with eight sections. You use it for things that do not need an app of their own.

## Open and close Kit

- Press `Super + K`. Press it again to close it.
- In a terminal or a script, run `ryoku-shell cheatsheet`.
- To open one section, name it.

```sh
ryoku-kit phone
```

The names are `downloads`, `bots`, `keys`, `commands`, `phone`, `devtools`, `typing` and `tools`.

The first time, Kit opens on **Keys**. After that it opens on the section you used last. `Esc` steps back, and closes Kit when there is nothing left to step back from. A click outside Kit closes it too.

## Move around

| Keys | What they do |
|---|---|
| `Ctrl + 1` to `Ctrl + 8` | Go to a section, in the order below |
| `Ctrl + Tab`, `Ctrl + Shift + Tab` | Next or previous section |
| `Ctrl + Page Down`, `Ctrl + Page Up` | Next or previous page in a section |
| `Ctrl + F` | Search all sections at once |
| `Ctrl + K` | List the actions for what is selected |

## The sections

### Downloads

Paste a link, choose what to fetch and start. It takes web links and torrents. You can also drop a link or a `.torrent` file on it. The list can be narrowed to **All**, **Active**, **Waiting**, **Done** or **Failed**, and **Settings** holds the download folder and speed limits.

### Bots

The bots from Ryoni, the agent app: what they are working on, their chats, and new tasks. It needs Ryoni to be running.

### Keys

Every keyboard shortcut, with a filter. `Enter` opens the shortcut in Ryoku Settings to change it. `Ctrl + Enter` lets you press a shortcut to find out what it does.

### Commands

A library of terminal commands, in **Ryoku**, **Linux** and **Saved**. `Enter` copies one. `Ctrl + Enter` runs it in a terminal, after you fill in any blanks. Commands marked **Careful** can only be copied. Add your own with `Ctrl + N`.

### Phone

**Ryoku Hub** pairs your phone, sends files both ways and mirrors the screen. **KDE Connect** shows the phone's notifications, contacts and apps, rings it, and can use it as a webcam or microphone.

Under **Ryoku Hub**, **Access** says what each phone may do.

> **Unstable** **Ryoni while locked** needs version 0.35 of the phone app, which is not released yet. It lets a phone go on working with Ryoni while the computer is locked; it cannot unlock it. It is on for newly paired phones and off for phones paired before Ryoku 2.1.1.

### Dev tools

Small tools that work without a network: a password generator, a UUID generator, a JSON formatter, Base64 and URL encoding, a JWT decoder, Unix time, a colour converter, a regular expression tester, a text comparison and a chmod calculator.

### Typing test

Test your speed by time, by number of words or with no limit. It keeps your history and statistics.

### Tools

Install an app from a file, such as an AppImage or a package, or make a video or picture smaller. It lists the files in your Downloads folder. **Compress for Discord** keeps a video under 10 MB and leaves the original as it was.
