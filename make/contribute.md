---
title: "Work on Ryoku"
description: "Change the desktop itself, fix a translation, and send your work in."
---

Ryoku's code is in [Ryoku-dev/ryoku](https://github.com/Ryoku-dev/ryoku). You need a running Ryoku computer, or Arch with Hyprland or niri.

## Branches

Work goes to `unstable-dev`. The `main` branch is what stable users run, and it only moves when a release is made. It takes no pull requests.

## Set up and try it

1. Fork the repo, clone your fork and switch to `unstable-dev`.
2. Turn on the checks that run when you commit:

```bash
git config core.hooksPath .githooks
```

3. Run the shell from your copy. It reloads when you change QML and leaves your own config alone:

```bash
ryoku/shell/dev-run.sh
```

4. Stop it when you are done:

```bash
ryoku/shell/dev-stop.sh
```

> **Careful** `ryoku/shell/deploy.sh` writes the configs from your copy into `~/.config`. Use it only when you want that.

## Before you send it

- Test the change on the running desktop, not only that the file reads without errors.
- Run `go build ./...`, `go vet ./...` and `go test ./...` in each Go module you changed.
- Check Lua with `luac -p`, shell scripts with `bash -n`, and QML with `qmllint`.
- Add a line to the `CHANGELOG.md` of the area you changed.

A commit subject reads `[area] scope: what it does`, in 72 characters or fewer. The areas are `global`, `installation`, `system`, `ryoku`, `apps`, `docs`, `test`, `tooling` and `release`. Do not skip the hooks.

Open one pull request for one change, against `unstable-dev`, and say how you tested it. The full guide is [CONTRIBUTING.md](https://github.com/Ryoku-dev/ryoku/blob/unstable-dev/CONTRIBUTING.md).

Report a security problem the way [SECURITY.md](https://github.com/Ryoku-dev/ryoku/blob/main/SECURITY.md) says, not in a public issue.

## Fix a translation

The translations are in `ryoku/i18n/catalog/`, and the files there are generated, so do not edit them.

1. Put your fix in `ryoku/i18n/catalog/overrides/<code>.json`.
2. Write it into the catalog:

```bash
python3 ryoku/i18n/tools/sync.py overrides
```

3. Send both files in a pull request.

A fix there is never overwritten, and every user gets it.

> **Unstable** The unstable version has translations for eight languages: English, German, Spanish, French, Hindi, Italian, Brazilian Portuguese and Russian.

## Another compositor

Ryoku talks to each compositor through one small program in `ryoku/wm/<name>/`, and the rest of the desktop never learns which one is running. A new compositor needs layer-shell and the other things listed in the guide, a way to talk to it while it runs and a config file that can be written for it. Start with [adding a window manager](https://github.com/Ryoku-dev/ryoku/blob/main/docs/adding-a-window-manager.md), and [compositors.md](https://github.com/Ryoku-dev/ryoku/blob/main/docs/compositors.md) for the exact contract.
