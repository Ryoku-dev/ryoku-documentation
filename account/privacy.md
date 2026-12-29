---
title: "What is sent where"
description: "What Ryoku, the Store, updates and Ember send over the internet, and how to switch it off."
---

Your files stay on your computer unless you use something that sends them. This page lists the main traffic.

## Updates and the Store

Updates come from `repo.ryoku.dev` and your distribution's servers. Ryoku and its apps look up releases on GitHub. The Store reads its catalogue from GitHub.

## Weather, holidays and lyrics

The weather comes from Open-Meteo. With no **Location** set, Ryoku asks `ipwho.is` where your internet address is. Set **Location** in [Time and language](../settings/system.md#language-and-time) to avoid that. The calendar gets public holidays from `nagerholidays.com` and lyrics come from `lrclib.net`, which receives the song's name, artist, album and length. When a player gives no cover picture, Ryoku looks for one at Deezer and then Apple, with the artist and the album or title.

## Install counts and crash reports

In Settings, open **System**, **About**, **Privacy**.

**Share install counts** is off until you turn it on. It then sends the ID of each new app or Store item you install, with a random one-use code, after a delay of one to six hours. Turning it off deletes what has not been sent.

Crash reports are never sent on their own. **Review a crash report** shows the last one, and nothing leaves unless you choose **Share summary**.

## Voice

By default speech is turned into text on your computer. If you choose a cloud service with your own key under **Voice and agents**, each recording goes to that service. **Forget API keys** removes the keys.

## Ember

When you use Ember, your messages, attached pictures or screenshots and what the app tells the model about its tools go through Ryoku to the companies that write the answer. A service that chooses the model may also get your latest message. For a voice command, or to find something on your screen, it can get your words, the names of apps and windows, the text shown there and a picture of the screen. Ryoku does not keep your messages or answers as part of usage records and does not train on them. It does keep usage numbers, your account details and service logs.

A model on your own computer keeps everything on it. To stop voice commands asking a decision model, set **Understand other ways of saying it with** to **Off** under **Voice and agents**. A model you connect with your own key gets your question under that company's terms.

To stop using Ember, sign out under **Ryoku Account**, or pick another model. The [privacy policy](https://ai.ryoku.dev/legal/privacy) names every company involved and lists what is kept and for how long.

## Ask

**Ask** in Settings and in Ryofiles uses the model you chose in Oni Helper. Nothing is sent until you send your question. If that model is Ember, it goes the way described under [Ember](#ember). With a model on your own computer it stays there.

In Settings the model gets your question, what was said before in the same window, the name of the open page, and each screen's number, connector, model, size and place. For each setting it looks up, it gets the name, the explanation, what the setting accepts and its value now, such as your hotspot's name. It gets no password or access key and no picture of your screen.

In Ryofiles the model gets your question, the name of the open folder and up to 12 names of the files you chose, or else of the files in it. It also gets what it needs to know about your files, such as names, folders, sizes and dates. A search can cover your whole home folder, or a drive you ask about. The contents of your files are not sent. With **Look inside documents** on, the model also learns which of the words it searched for are in which document.

For selected text, see [what Oni Helper sends](../apps/oni-helper.md#what-is-sent).

## Oni Vision

While [Oni Vision](../apps/oni-helper.md#oni-vision) works, pictures of your screen and the text of the app in use go to the model you choose. It also gets the preferences you told it and your recent tasks, unless you turn that off. A provider gets nothing until you allow it, and a model on your own computer keeps your screen there.

Password managers are hidden from the pictures unless you change that. You can also let Oni see one app only. In live voice, your speech is turned into text on your computer.

## Cards and the phone

The card binder checks badges against a list at `team.ryoku.dev`. The phone link talks to your phone over your network or Tailscale.
