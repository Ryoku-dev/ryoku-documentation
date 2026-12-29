---
title: "Commands"
description: "What you can type in a terminal to run Ryoku, Ryostore and the wallpaper app."
---

Words in angle brackets stand for something you fill in. Run `ryoku help` for the list on your computer.

## ryoku

Updates, repairs and plugins.

| Command | What it does |
| --- | --- |
| `ryoku update` | Updates Ryoku and reloads the desktop. `--system` also updates the rest of your system. |
| `ryoku track <stable\|unstable\|vX>` | Moves you to another track or to one release. |
| `ryoku channel` | Shows the track you are on. |
| `ryoku status` | Shows your track, version, waiting changes and number of snapshots. |
| `ryoku version` | Shows the version. |
| `ryoku rollback` | Lists releases and snapshots. `--to <tag>` goes back to a release. |
| `ryoku snapshots` | Lists system snapshots. |
| `ryoku doctor` | Checks the desktop and fixes what is safe to fix. `--check` only reports. |
| `ryoku verify` | Reports where your packages differ from the release. |
| `ryoku debug` | Prints a report to share in a bug report. |
| `ryoku reload` | Restarts the shell and reloads the window manager. |
| `ryoku reset <file>` | Drops your change to a file and goes back to Ryoku's version. Without a file it asks, then resets all of them. |
| `ryoku recovery` | Last resort: installs Ryoku again from the stable branch and overwrites its config files. |
| `ryoku import <path>` | Brings in keybinds and settings from another setup. |
| `ryoku apps list` | Lists Ryoku's own apps with their versions. |
| `ryoku plugin add <git-url or folder>` | Checks a plugin and installs it. See [Plugins](../subshells/plugins.md). |
| `ryoku bar list` | Lists the parts of the bar. `add`, `remove`, `move`, `show` and `hide` change them. |
| `ryoku bind list` | Lists shortcuts. `set` and `reset` change one. |
| `ryoku profile status` | Shows the state of your user profile. |
| `ryoku secureboot status` | Shows Secure Boot. `enable` and `disable` turn it on or off. |
| `ryoku browser install <firefox or zen>` | Adds the Ryoku add-on to your browser. `status` and `remove` also work. |
| `ryoku agent` | Lets AI agents find and use the desktop. |
| `ryoku help` | Lists the commands. |

## ryoku-shell

Talks to the running shell. The shortcuts use these commands.

| Command | What it does |
| --- | --- |
| `ryoku-shell launcher` | Opens the app launcher. |
| `ryoku-shell clipboard` | Opens the clipboard history. |
| `ryoku-shell settings` | Opens Ryoku Settings. |
| `ryoku-shell subshell-settings` | Opens or closes the settings of the subshell in use. |
| `ryoku-shell cheatsheet` | Opens Kit, the shortcuts sheet. |
| `ryoku-shell tools` | Opens the tools panel. |
| `ryoku-shell overview` | Shows every workspace. |
| `ryoku-shell power` | Opens the power menu. |
| `ryoku-shell wallpaper-picker` | Opens the wallpaper picker. |
| `ryoku-shell visualizer` | Shows or hides the audio visualiser. |
| `ryoku-shell visualizer-overlay` | Raises the visualiser above windows, or puts it back. |
| `ryoku-shell lock` | Locks the screen. |
| `ryoku-shell suspend` | Puts the computer to sleep. |
| `ryoku-shell voice` | Starts or stops voice typing. |
| `ryoku-shell studio open` | Opens Card Studio. |
| `ryoku-shell plugin <id>` | Opens or closes a plugin's panel. |
| `ryoku-shell shells apply <id>` | Switches to a subshell. |
| `ryoku-shell barstyle <id>` | Switches the bar only. |
| `ryoku-shell dock <show, hide, edge, autohide, pin, unpin or list>` | Changes the dock. |
| `ryoku-shell theme <name>` | Applies a colour scheme. `theme catalog` lists them. |
| `ryoku-shell colours <ryoku or wallpaper>` | Uses Ryoku's own colours or the wallpaper's. |
| `ryoku-shell gtk apply <light or dark>` | Sets the light or dark mode of GTK apps. |
| `ryoku-shell powerprofiles state` | Shows the power profile. `set <profile>` changes it. |
| `ryoku-shell audio <up, down or mute>` | Changes the volume. |
| `ryoku-shell folders` | Colours your folders to match the palette. |
| `ryoku-shell reload` | Restarts the shell. |
| `ryoku-shell status` | Shows what the shell is running. |
| `ryoku-shell ping` | Answers `ok` when the shell is running. |
| `ryoku-shell quit` | Stops the shell. |

## ryogami

The wallpaper app.

| Command | What it does |
| --- | --- |
| `ryogami wallpaper set <path>` | Sets a wallpaper. `--screen <output>` picks the display. |
| `ryogami settings get <key>` | Reads a wallpaper setting. `set` and `reset` change it. |
| `ryogami depth set` | Sets up the depth effect. `depth clear` removes it. |
| `ryogami upscale start <file>` | Makes an image or video larger. `status` and `cancel` follow it. |

## ryostore

Ryostore from a terminal.

| Command | What it does |
| --- | --- |
| `ryostore install subshells <id>` | Installs a subshell without switching to it. |
| `ryostore remove subshells <id>` | Removes it. |
| `ryostore sources list` | Lists the stores it reads. `add <url>`, `remove`, `enable` and `disable` change them. |
| `ryostore open library` | Opens Ryostore on a page: `discover`, `library`, `category` or `sources`. |
| `ryostore new <kind> <name>` | Starts your own subshell, widget, bar, dock or launcher. |
| `ryostore test <folder>` | Checks it and puts it on this computer. |
| `ryostore submit <folder or rice>` | Sends it to the Store. |
