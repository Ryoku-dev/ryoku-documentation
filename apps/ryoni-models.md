---
title: "Ryoni: models"
description: "Connect Ember, your own plan or key, or a model on your computer, and see what is sent where."
stable: "0.5.25"
unstable: "0.8.8"
maker: "Ryoku"
licence: "GPL-3.0"
source: "[Ryoku-dev/ryoni](https://github.com/Ryoku-dev/ryoni)"
---

A model is what answers in [Ryoni](ryoni.md). You add one under **Settings**, **Models**, with **Add a provider**, which asks how you want to pay.

![Ryoni's model settings, with a model server on this computer added under Add a provider](../images/apps/ryoni-models.webp)

## Ember

[Ember](../account/ember.md) is Ryoku's own model, part of a paid plan on your [Ryoku Account](../account/index.md). Sign in to the account and new chats open on it, with no key to paste. It works only in Ryoni and Ryoku. It may not be available in your country.

## Free providers

Choose **Free**. Add a free key for Groq, Cerebras, Google AI Studio, NVIDIA, OpenRouter, Mistral, Codestral, Z.ai, Ollama Cloud or Cohere, or start without a key on Kilo Gateway. Each has a daily limit.

## Your own plan or key

- **A plan you pay for**: sign in with a monthly plan you already have, such as Claude Pro or ChatGPT Plus. Your browser opens for the sign-in.
- **API key**: paste a key from the provider's website. The provider bills you for what you use.

## Ryoni Auto, Free and Paid

These put several providers behind one name. **Ryoni Free** uses only free ones. **Ryoni Auto** tries the free ones first, then the paid ones you turned on. **Ryoni Paid** uses your paid keys in your order. If one provider cannot answer, the next one does.

## A model on your computer

Choose **On this computer** and run a model server yourself, such as Ollama or LM Studio. Give its address, which must be on the same computer, and a model name. Set **Context window (tokens)** to match the server. **Custom server** takes any other OpenAI-compatible address.

> **Unstable** A **Local models** page finds models that fit your hardware, downloads them and runs them with llama.cpp, Ollama or Strata.

## Other agents

Under **Other agents** you can run chats with Claude Code, Codex, OpenCode, Pi, little-coder or OMP instead of Ryoni's own agent. Each signs in with its own account. Bots always use Ryoni.

## What is sent where

| What | Goes to |
| --- | --- |
| Your chat, and what the agent read | The model providers it answers with. **Ryoni Free** and **Ryoni Auto** may try several |
| Web searches | DuckDuckGo, then Exa |
| Update checks | GitHub and the OMP build server |
| Voice and connectors | Their own services, only after you turn them on |

With a model on your computer, the model reads your chat there. Web searches and update checks still go out. Ryoni sends no usage or crash reports.

## Keys

Your model keys stay on this computer, in files that only your account can read.

See [What is sent where](../account/privacy.md) for the rest of Ryoku.
