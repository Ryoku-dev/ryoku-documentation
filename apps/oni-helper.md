---
title: "Oni Helper and Oni Vision"
description: "Ask about selected text, translate or rewrite it, and let an AI agent use your computer."
maker: "Ryoku"
licence: "GPL-3.0"
source: "[Ryoku-dev/oni-helper](https://github.com/Ryoku-dev/oni-helper)"
---

Oni Helper puts a small menu next to text you select, so you can explain, translate or rewrite it, or ask a question about it. Computer use lets an AI agent look at your screen and use your mouse and keyboard.

![Selected text in a window with the Oni Helper menu under it, offering to ask, translate, explain or summarise](../images/apps/oni-helper.webp)

## Get Oni Helper

Oni Helper comes inside [Ryoni](ryoni.md), on Arch Linux and CachyOS. There is no Ryoni package for Void Linux or Fedora.

1. Open **Settings**, **Apps**, **Oni Helper**, and press **Open in Ryoni**.
2. Press **Install Oni Helper**.
3. Restart your browser if you want the menu on web pages.

It uses [Ember](../account/ember.md) if your Ryoku Account has a plan with it. Without the plan you can use [free asks](../account/ember.md#free-asks), or choose a model on the same page. See [Ryoni: models](ryoni-models.md).

## Ask about text

1. Select text in an app.
2. Press `Super + Alt + Space`, or `Super + Shift + O` for the actions.
3. Pick an action or type a question.

The actions are **Translate**, **Explain**, **Summarize**, **Answer this question**, **Explain code**, **Improve writing**, **Fix grammar**, **Make shorter**, **Make longer** and **Reply**. A single word to translate gets a dictionary card.

In an answer you can type a follow-up, press **Regenerate**, **Copy**, **Replace** where the editor allows it, **Read aloud** (needs a voice on the computer), or **Pin: keep it open**.

In Ryoku Settings and in [Ryofiles](ryofiles.md#ask), an **Ask** button opens Oni Helper for a job in that app. You see what would change, and nothing changes until you say yes.

![Oni Helper's answer window explaining the selected passage, with buttons to copy, read aloud and regenerate, and a box for a follow up](../images/apps/oni-helper-answer.webp)

## In the browser

Turn on **Show on browser selections** to get the menu when you select text on a page. It works in Firefox, Zen, LibreWolf, Chromium, Chrome, Brave, Edge and Vivaldi. Confirm the **Ryoku** extension if the browser asks.

On a web page, right-click a picture and choose **Ask Oni about this image**. In Oni's settings you can see and remove the sites and apps it must not read.

## What is sent

Selecting text sends nothing. When you run an action or send a question, the model you chose gets the text, the site's name for a web page, and what you add yourself. **Page** adds the page's title and address.

Answers stay in memory, the newest 32. One you have not used for two hours goes away the next time you ask something. Text you keep is saved on this computer.

## Keys

| Keys | Does |
| --- | --- |
| `Super + Alt + Space` | Ask about the selection, or close |
| `Super + Shift + O` | Show the actions |
| `Esc` | Stop a reply or close |
| `Shift + Enter` | New line in your question |
| `Alt + Down` | Change the model |

## Computer use

An agent such as Ryoni, Claude Code or Codex can look at the screen and use the mouse and keyboard. It is off until you turn it on.

1. Open **Settings**, **Apps**, **Voice and agents**.
2. Turn on **Let AI agents use this computer**.

Stop it at any time with `Super + Ctrl + Escape`. Agents then stay stopped until you press **Resume** under **Hand control back to agents**. Moving your own mouse or pressing a key makes an agent wait.

The pictures of your screen go to the model the agent uses. Close private windows first.

### Oni Vision

Oni Vision is [Ryoni](ryoni.md)'s own computer use.

1. Open **Vision** in Ryoni's left rail and press **Turn on Oni Vision**.
2. Choose **Drive**, **Background**, **Guide** or **Dry run**. In **Drive** Oni uses your mouse and keyboard. In **Guide** it points and you click.
3. Say what you want done and press **Start**.

A provider gets nothing of your screen until you allow it. Unless you change it in Oni Vision's settings, the last press on a Send, Pay or Delete button is yours. If you have turned computer use off in Ryoku Settings, Oni Vision stays off too. See [what is sent](../account/privacy.md#oni-vision).

## Update and remove

Oni Helper updates with Ryoni. If Ryoni says it carries a newer version, press **Update**. To remove it, press **Uninstall Oni Helper** in Ryoni's Oni Helper settings. Your settings and saved text stay.

## When something is wrong

- **Shortcut unavailable**: another action uses the keys. Free them under [Shortcuts](../settings/shortcuts.md).
- **Oni Helper is installed** but does not answer: press **Start Oni Helper**.
- The browser menu is missing: restart the browser and allow selections in the Ryoku menu.

## Who made it

Ryoku. It began as part of the Ryoku desktop.
