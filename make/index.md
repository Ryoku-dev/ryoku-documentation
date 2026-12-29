---
title: "Start making"
description: "What you can make for Ryoku, and which of the pages here to read for it."
---

You can add things to Ryoku without changing the desktop itself. Pick the kind that matches your idea.

| You want to make | It is a | Read |
|---|---|---|
| A whole desktop, or one bar, dock or launcher | Store addition | [A subshell or a part](subshell.md) |
| A widget for the wallpaper | Store addition | [A subshell or a part](subshell.md) |
| A small add-on that others install from your git repo | plugin | [A plugin](plugin.md) |
| A saved look: wallpaper, colours and window style | rice | [A rice](rice.md) |

Changing Ryoku itself, or translating it, is covered in [Work on Ryoku](contribute.md).

## Start a Store addition

`ryostore new` makes a folder that already works, so you change it bit by bit. It takes `subshell`, `widget`, `bar`, `dock` or `launcher`, then a name:

```bash
ryostore new widget rain-clock
```

This example makes a folder called `ryoku-widget-rain-clock`. A bar, dock or launcher gets a folder that starts with `ryoku-other-`.

You then test it on your own computer and send it in. [Your work in the Store](submit.md) has those steps.

A short guide with pictures of the four styles is at [ryoku.dev/develop](https://ryoku.dev/develop).

## What you need

The Store tools need `python3`, `git` and ImageMagick. Sending your work also needs a GitHub account and the `gh` command.
