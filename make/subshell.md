---
title: "A subshell or a part"
description: "Start a subshell, bar, dock, launcher or widget, and try it on your own computer."
---

A subshell is a whole desktop design. Its bar, dock and launcher are parts, and people can use one part with the rest of somebody else's. A widget sits on the wallpaper.

## Start a folder

1. Make the folder, with the kind and a name:

```bash
ryostore new subshell paper-desktop
```

2. Put it in a public GitHub repo with the same name as the folder.
3. Open `item.toml` and write the name, summary and description.

The kinds are `subshell`, `widget`, `bar`, `dock` and `launcher`. For anything else, such as a lock screen or a clipboard, start from the closest one.

## What is in the folder

| Path | What it holds |
|---|---|
| `item.toml` | the name, version, authors, licence and what the addition touches |
| `qml/components/` | one folder for each part, such as `bar`, `dock` or `launcher` |
| `qml/components/<kind>/<id>/Main.qml` | the file Ryoku opens for that part |
| `data/` | presets and settings |
| `README.md`, `preview.webp`, `screenshots/` | what people see in the Store |
| `LICENSE`, `NOTICE` | the licence, and the credit you ask for |

A widget has `Widget.qml` and `roster.json` in place of `Main.qml`. A part must not load files from the root of another part.

## Say what it touches

If your code uses keybinds, the network, a browser, somebody's files or another sensitive thing, add an `[access]` section with one sentence for each. People read it before they install.

```toml
[access]
network = "Gets the forecast from open-meteo.com once an hour."
```

## Try it

1. Check the folder and put it on your computer:

```bash
ryostore test ryoku-subshell-paper-desktop
```

2. Turn it on where the command tells you, and use it for a few days.
3. After a change, run the same command again.
4. When you are happy, run this:

```bash
ryostore test ryoku-subshell-paper-desktop --done
```

`--done` looks for errors your files left in the shell's log, takes the addition off again and checks that nothing keeps running. `--check` only checks the folder, and `--remove` takes it off your computer.

Try light and dark, all four styles and a second screen if you have one. Use Ryoku's own colours and shapes so your work follows what people picked.

## Measuring

You do not measure what your work costs to run. The Store measures every version in its own lab, so leave a `measurements/` folder out. A check that says measurement pending has not failed.

## More detail

- [Building a subshell](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/docs/modular-subshells.md)
- [Every field in item.toml](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/docs/items.md)
- [Porting a shell that exists](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/docs/porting.md)
- [The four styles](https://github.com/Ryoku-dev/ryoku/blob/main/docs/lithic/styles.md)
