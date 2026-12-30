# Gemini
Last checked: 2026-12-26 · Level: everyone → builders

## In plain English
Gemini is Google's AI assistant. You can type or talk to it on the web, on your phone and on a Mac or Windows computer, and it can work with Google apps you already use, such as Gmail and Calendar. Like its rivals, it now does tasks as well as answering questions: it can organise your calendar, draft replies or fill in forms, and it asks before important steps. There is a free version, and paid plans mostly buy you more usage and stronger models.

## When you'd use it
- Your email, calendar and files are already in Google, and you want help across them.
- You want to talk through a problem out loud, or point your phone camera at something and ask about it.
- You want a report researched, or an image or slide deck made, without paying first.

## What it's good and bad at
- **A lot is free.** Deep Research, Canvas, image generation, slide generation, connected apps and Tasks are listed for people with no paid plan; video generation, the daily brief and scheduled actions need one. ([Gemini limits](https://support.google.com/gemini/answer/16275805?hl=en))
- **An agent that keeps going.** Since 2026-12-14, Gemini agent works in one ongoing conversation: it gives a morning rundown, flags urgent email and double-bookings, drafts Gmail replies and organises Calendar. It is free for eligible adults in the US, Canada, Australia and South Korea, with more countries planned for early 2027. See [Gemini agent](../agents/gemini-agent.md). ([Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/))
- **Voice that does things.** Gemini Live can take several to-dos in one conversation and carry on after you hang up. Those task features exclude the EEA, UK, Switzerland and Nigeria. ([Gemini release notes](https://gemini.google/release-notes/))
- **Computer use on Mac.** It can click and type in Mac apps and websites, and opened to free users on 2026-12-15 in some countries. Google warns that some actions can't be undone, and that untrusted content on screen could manipulate it. ([Gemini release notes](https://gemini.google/release-notes/), [Gemini Help](https://support.google.com/gemini/answer/18956635?hl=en-GB))
- **It can be wrong.** Google says Gemini can present inaccurate information as fact, and that you shouldn't rely on it for medical, legal or financial advice. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en))
- **People may read some chats.** Reviewers see a subset, and reviewed chats are kept for up to three years even if you delete them. Don't enter anything confidential. Temporary chats aren't used to train models. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en))
- **Features depend on where you live.** Launches often start in the US, in English, on personal accounts for people 18 and over, so check the note on each one. ([Gemini release notes](https://gemini.google/release-notes/))

**Price tier** (US prices):

| Plan | Price per month | Usage compared with free | Context window |
| --- | --- | --- | --- |
| Free | $0 | Standard | 32,000 tokens |
| Google AI Plus | $4.99 (as of 2026-12-04) | 2x | 128,000 tokens |
| Google AI Pro | $19.99 (as of 2026-12-21) | 4x | 1 million tokens |
| Google AI Ultra | from $99.99 (as of 2026-12-21) | 5x or 20x Pro | 1 million tokens |

Usage refreshes every five hours until you reach a weekly limit. ([Gemini limits](https://support.google.com/gemini/answer/16275805?hl=en), [Gemini subscriptions](https://gemini.google/subscriptions/), [Google AI plans](https://one.google.com/about/google-ai-plans/))

## Going deeper
- **Which model you get.** Gemini Helium (2026-12-18) is rolling out to everyone in the app and is the default for the new agent. Free users get it only when automatic selection decides a prompt needs it; Google says most free prompts go to the lighter Flash-Lite. ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/))
- **Bigger models are paid.** Pro and Ultra subscribers can pick Gemini 4 Neon. Gemini 4 Carbon was announced for Ultra only. ([Neon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/), [Carbon](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/))
- **Context differs by plan, not just by model.** The free app holds 32,000 tokens, so a long document that fits on Pro may not fit on Free. See [Context](../engineering/context.md). ([Gemini limits](https://support.google.com/gemini/answer/16275805?hl=en))
- **Where the agent runs.** Its background web work happens in isolated virtual machines on Google Cloud, and sending messages or buying things needs your confirmation. ([Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/))
- **How long chats are kept.** Saved history deletes itself after 18 months by default, adjustable to 3 or 36 months or never. With history off, chats still stay with your account for about two months. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en))
- **For developers.** The same model family is sold through the Gemini API and AI Studio; Helium costs $1.50 / $7.50 per million input / output tokens. See [Models](../models/README.md). ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/))

## What the pros say
- 2026-11-24: Simon Willison counts the Gemini 4 family among the models that recently got much better at 3D modelling, and says Gemini 4 Neon "may count as well" as part of the top class of models. ([Simon Willison](https://simonwillison.net/2026/Nov/24/llm-inflection-points/))
- 2026-11-12: On launch day, Simon Willison noted that Gemini 4 Hydrogen, Google's cheapest Gemini 4 model, still cost about 15 times as much per token as Claude Haiku 5.5 or GPT-6 Luna. ([Simon Willison](https://simonwillison.net/2026/Nov/12/))

## Further reading
- [Gemini release notes](https://gemini.google/release-notes/), every app update with its regions and plans (beginner)
- [Meet the new Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/), Google (beginner)
- [Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en), what is kept and who can see it (beginner)
- [Gemini limits by plan](https://support.google.com/gemini/answer/16275805?hl=en), Gemini Help (beginner)
- [Introducing Gemini Helium](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), Google (advanced)

## Changelog
- 2026-12-29: Linked the new Gemini agent page; other facts not re-checked.
- 2026-12-26: Refreshed against sources; Gemini 4 Neon replaces Argon as the model listed for Pro and Ultra, because Google's plans page no longer names Argon.
- 2026-12-21: Page created.
