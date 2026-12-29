---
title: "Your work in the Store"
description: "Test your addition, send it to the Store, and what happens after that."
---

This page is for a subshell or a part. To send a saved look, see [A rice](rice.md).

## Send it

1. Test it, use it, and finish the test with `--done`, as described in [A subshell or a part](subshell.md#try-it).
2. Commit your work and push it to your public GitHub repo.
3. Run this:

```bash
ryostore submit ryoku-widget-rain-clock
```

It asks you to confirm three promises, then opens the pull request, filled in. It does not send a version you have not tested on your computer.

## What the Store asks for

- One addition in one repo, with everything it needs inside. The repo name starts with `ryoku-subshell-`, `ryoku-widget-` or `ryoku-other-`.
- At least five different, sharp WebP pictures of it in use, 1280 by 720 or larger. `preview.webp` is 1920 by 1080.
- A description that says first what it is, then what it does.
- A README under 250 words, not counting credits.
- One sentence in `item.toml` for everything it touches.
- It works in all four styles, light and dark.
- Credit and licences of the work you built on are kept.
- Nothing for adults only, and nothing that changes settings unless the person asked for it.
- You keep it working when new Ryoku versions come out.

AI help is allowed if the result is good. The full list is in the Store's [contributing rules](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/CONTRIBUTING.md).

## After you send it

Checks run on their own. A pull request that breaks the rules can close by itself. If a check fails you have a week to fix it: change your repo, test again and run `ryostore submit` again.

People review in their free time, so it can take long. Raise `version` in `item.toml` for every update.

An accepted addition reaches people on Ryoku's unstable version first. A maintainer then moves it to stable, one item at a time.

## Your work stays yours

An original subshell, widget or bar belongs to the person who made it. The Store refuses a copy published as somebody's own work. Building on one is welcome if you:

- say at the top of your README `Based on <subshell> by <maker>, made for Ryoku (<link>)`
- say what you changed
- keep its licence, and its `NOTICE` if it has one

If there is a copy of your work in the Store, [open an issue](https://github.com/Ryoku-dev/ryostore/issues/new) with links to both.

## A store of your own

You do not have to use Ryoku's Store. Any web address that serves static files over HTTPS can be a store, and people add it with `ryostore sources add <address>`. See [Host a store](https://github.com/Ryoku-dev/ryostore/blob/unstable-dev/docs/host-a-store.md).
