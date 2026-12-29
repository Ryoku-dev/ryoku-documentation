---
title: "Ryoni"
description: "A desktop app for chats, coding and bots that work for you."
stable: "0.8.9"
unstable: "0.8.9"
maker: "Ryoku"
licence: "GPL-3.0"
source: "[Ryoku-dev/ryoni](https://github.com/Ryoku-dev/ryoni)"
---

Ryoni is where you chat with AI agents, let them work in your project folders and give bots jobs to repeat. It runs on your computer, and you choose which [models](ryoni-models.md) answer.

![A coding chat in Ryoni, with the answer, a short piece of code and a table of checks, and past chats listed on the left](../images/apps/ryoni.webp)

## Get it

The Arch Linux and CachyOS installers include it unless you untick it. Otherwise open **Settings**, **Apps**, **Ryoku apps** and press **Install**. There is no package for Void Linux or Fedora.

## First use

1. Open **Ryoni** from the launcher.
2. Connect a model. With a Ryoku Account plan that has [Ember](../account/ember.md), it is ready. Otherwise press **Add provider**.
3. Press `Ctrl + N`, type what you want and send it.

> **Careful** New chats and bots start with **Full access**. The agent edits files and runs commands without asking. Choose **Ask for approval** below the message box before you send, if you want to check each step.

The levels are **Read-only tools**, **Ask for approval** and **Full access**. Desktop changes, passwords and anything a connector or the secrets store touches always ask first. A chat with **Full access** may look at your screen without asking.

## Chats and projects

The left rail has **Chat** for talking, **Code** for work on files and **Vision** for [jobs on your screen](oni-helper.md#computer-use). In Code, pick a project folder below the message box. **Explore project** and **Review changes** write a first question for you.

`Ctrl + K` finds chats, bots and actions. A deleted chat stays in **Recently deleted** for 30 days.

## The side panel

A chat can open these beside it: **Browser**, **Terminal**, **Files**, **Diff**, **Subagents**, **Side chat**, **Desktop** and **Ryoport**. **Desktop** is [computer use](oni-helper.md#computer-use). **Ryoport** shows your [machines](ryoport.md), after you turn on its integration in Ryoni's settings.

## Bots and teams

1. Open **Bots** and press **New bot**. Choose a role, or start from nothing.
2. Each bot has its own folder, chats and notes. Choose a project if it should work there.
3. Press **New goal**, or type `/goal` and what you want, to give it a job.

Questions and decisions wait in **Inbox**. The **...** menu at the top of **Bots** has **Teams and plans**, where **New team** puts bots together and you set shared chats, deadlines and spending limits. **Team map** shows who works with whom.

![Ryoni's Bots page, with a team of named bots on the left, a chat with a developer bot and its tasks and runs on the right](../images/apps/ryoni-bots.webp)

## Schedules

Open **Schedule** and press **New automation**. You need at least one bot. A task repeats hourly, daily, on weekdays, weekly or once, or follows a cron or RRULE line. To keep them running with the window closed, turn on **Start at sign-in** in Ryoni's settings.

## Git and GitHub

The **Diff** panel shows what changed. In a project folder the sidebar has **Issues** and **Pull requests** at the bottom, and **Project map**, for its GitHub repositories. Sign in first with `gh auth login` in a terminal.

## Memory

Ryoni looks back at chats and keeps lasting facts and finished work. Each change shows under the answer it came from, with **Undo**. You can read and edit all of it, or turn off **Learn from chats**, under **Settings**, **Memory**.

## Doctor

On Ryoku, Ryoni comes with a bot called Doctor. Run `ryoku doctor --ask` to open a chat about what is wrong. It asks before each repair, and your password never reaches the model. See [Doctor](../keep/doctor.md).

There is also a Settings bot. Say what should be different in Ryoku Settings and it finds the setting. You see each change on a card, and it is made only after you allow it.

## Keys

| Keys | Does |
| --- | --- |
| `Ctrl + N` | New chat |
| `Ctrl + K` | Search |
| `Ctrl + ,` | Settings |
| `Ctrl + B` | Show or hide the sidebar |
| `Ctrl + Tab` | Switch between recent chats |

## Files

Your chats, bots and keys are in `~/.local/state/ryoku/ryoni-engine`. Models that Ryoni downloaded are in `~/.local/share/ryoni-local`, and they stay when you remove Ryoni.

## Update and remove

`ryoku update` updates it. Ryoni can also show **Update** above **Settings**. To remove it, press **Remove** in **Settings**, **Apps**, **Ryoku apps**. Your chats and settings stay. If Oni Helper is installed, the same window offers to remove it too.

## When something is wrong

- No answer: check the model in the message box and under [models](ryoni-models.md).
- Schedules did not run: turn on **Start at sign-in** and look at **Service status**.
- Something else: **Ask Doctor** in the left rail, or see [Get help](../keep/help.md).

## Who made it

Ryoku. Credits are in the app under **Settings**, **About**.
