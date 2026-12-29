---
title: "A plugin"
description: "Make a small add-on for the desktop, check it and share it from a git repo."
---

A plugin is a small add-on that you write and others install from a git address. You write the logic and one view. Ryoku draws the surface around it and lets the user place it.

To add bars, docks, widgets or whole desktops to the Store, see [A subshell or a part](subshell.md) instead.

## Start one

```bash
ryoku plugin new my-clock
```

The folder appears in `ryoku-plugins` inside your Documents folder, with a working example and a first git commit. An id uses lowercase letters, digits and dashes.

## Kinds

Choose where the plugin shows with one option. Without one you get `--bar`.

| Option | Where it shows |
|---|---|
| `--bar` | on the bar, with a panel that opens under it |
| `--desktop` | on the wallpaper, as a widget you can drag and resize |
| `--popout` | as a panel from a screen edge or the middle of the screen |
| `--sidebar` | as a card in Quick settings |

A bar plugin shows while the **QS Bar** bar style is in use.

## The files

| Path | What it holds |
|---|---|
| `manifest.json` | name, version, author, licence, where it shows and its settings |
| `service/Main.qml` | the logic, with no interface |
| `content/Widget.qml` | the one view |
| `content/Panel.qml` | the panel of a bar plugin |
| `bin/` | scripts the plugin runs |
| `README.md`, `LICENSE`, `AGENTS.md` | what it is, its licence and the rules |

Name every extra file in the `files` list of `manifest.json`. Ryostore installs only the files on that list.

Settings are not drawn by you. List them under `metadata.settings` in the manifest, and Ryoku shows the controls.

## Permissions

A plugin is not sandboxed, so say what it does:

- every program it runs, in `dependencies.commands`
- every server it contacts, in `capabilities.network`
- every command it runs as administrator, in `capabilities.privileged`, only through `pkexec` and only after a click

It must not use `sudo`, hold passwords or keys, ship compiled programs or links to other files, or write outside its own folders.

## Check and install it

1. Check the folder:

```bash
ryoku plugin validate <folder>
```

2. Install it on your computer. Add `--bar` for a bar plugin:

```bash
ryoku plugin add <folder>
```

3. Turn it on in **Desktop add-ons** in Settings. A desktop widget is added from **Edit desktop** on the desktop instead.

Some findings stop the install. Others are only warnings.

A pop-out can also be opened with `ryoku-shell plugin <id>`, which you can bind to a key.

## Share it

Push the folder to a public git repo. Others install it with `ryoku plugin add <git-url>`.

`ryoku plugin export <id>` copies an installed plugin into a folder with a file list and a catalogue entry, for [a store of your own](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/docs/host-a-store.md).

The full rules are in [docs/plugins.md](https://github.com/Ryoku-dev/ryoku/blob/main/docs/plugins.md).
