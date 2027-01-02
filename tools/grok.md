# Grok
Last checked: 2026-12-27 · Level: everyone → builders

## In plain English
Grok is the AI assistant from xAI, the company now called SpaceX Super Intelligence (SpaceXSI). You can use it on its own website and phone apps, or inside X, the social network formerly called Twitter. Its main difference from rivals is that it can search public posts on X as well as the web, which helps when you want to know what people are saying right now. It also does the usual things: chat, voice, reading your files, and making images and video. There is a free version, and paid plans bundle Grok with X's own paid features.

## When you'd use it
- You want a quick read on how people on X are reacting to a game, a launch or a news story.
- You already pay for X and want an AI assistant included.
- You want to turn an idea into a short video or an image inside a chat.

## What it's good and bad at
- **Live posts from X.** Grok can decide to search public X posts and the web before it answers. Posts can be wrong, so open the sources. ([X Help](https://help.x.com/en/using-x/about-grok))
- **Your files and accounts.** It reads PDFs, spreadsheets, code and audio, and connects to Gmail, Google Calendar, Google Drive, Outlook and others so you can search them in chat. ([Grok docs](https://docs.grok.com/grok/overview))
- **Images and video.** Both are made in the chat, and always carry a Grok watermark. ([Grok FAQ](https://docs.grok.com/grok/faq))
- **It can be confidently wrong.** X's own help page says to check anything Grok tells you, and not to share personal or sensitive information with it. ([X Help](https://help.x.com/en/using-x/about-grok))
- **Your chats may train the model unless you say no.** In the Grok app, turn off "Improve the model" under Settings, Data Controls. Private Chat is never used for training and is deleted within 30 days. ([Grok safety page](https://grok.com/safety))
- **X has its own switch.** X may share your public posts and your Grok chats with xAI for training. Turn that off in X's Privacy & Safety settings, under data sharing. ([X Help](https://help.x.com/en/using-x/about-grok))
- **Not for young children.** It isn't directed at under-13s, and the company asks parents to monitor teenagers' use. ([Privacy policy, updated 2026-12-11](https://spacexsi.com/legal/privacy-policy))

**Price tier** (The X Subscription, prices as announced 2026-10-12):

| Plan | Price per month | What you get |
| --- | --- | --- |
| Free | $0 | Limited daily Grok use |
| Plus | $8 | More Grok use, X checkmark, fewer ads |
| Premium | $30 | 4x Plus usage, SuperGrok, Grok Bot, ad-free scrolling on most of X |
| Super | $100 | 15x Plus usage, all features |
| Ultra | $200 | 50x Plus usage, all features |

People on an older SuperGrok or X Premium plan keep it, at the same price, unless they choose to switch. ([The X Subscription](https://grok.com/news/x-subscription), [pricing](https://grok.com/pricing))

## Going deeper
- **Names to keep straight.** Grok is the chat app. Grok Build is the coding product; Cursor was renamed Grok Build on 2026-11-30. Grok Bot is a separate agent with its own cloud computer that keeps working in the background. See [Grok Bot](../agents/grok-bot.md). ([Cursor is now Grok Build](https://grok.com/news/cursor-is-now-grok-build), [Grok Bot FAQ](https://docs.grok.com/grok-bot/faq))
- **One shared allowance.** Paid plans draw on a single weekly pool across Grok products. Video and long coding runs use it faster, and so does voice, which counts idle time too. When it runs out, paid features pause until it resets or you buy credits, but free-level chat and voice still work. ([Grok FAQ](https://docs.grok.com/grok/faq))
- **Which model you get.** Since 2026-10-03, Grok 4.7 powers Expert mode on grok.com, and Fast mode for paying users. ([Grok changelog](https://grok.com/release-notes))
- **Grok 5 is in a limited beta.** Announced 2026-12-31, and you have to apply. In the API it is open only to selected enterprise teams, with a 576,000-token context window. List price is $2 / $6 per million input / output tokens, half that during the beta, and double for prompts of 256,000 tokens or more. No date is given for a wider release. ([SpaceXSI](https://spacexsi.com/news/grok-5), [Grok models](https://docs.grok.com/developers/models), [Grok 5 guide](https://docs.grok.com/developers/grok-4-7))
- **For developers.** Grok 4.7, the current model outside the beta, costs $2 / $6 per million input / output tokens. Web search and X search are available as tools. See [Models](../models/README.md). ([Introducing Grok 4.7](https://spacexsi.com/news/grok-4-7), [Grok docs](https://docs.grok.com/developers/models))
- **Sudden traffic spikes are throttled.** Since 2026-12-14 a sharp jump in API use can return a 429 error with the code `slow_down`, so ramp up gradually. ([Grok API release notes](https://docs.grok.com/developers/release-notes))
- **Encrypted chats stop being private from Grok.** Adding @Grok to an encrypted X group chat lets X and the company read messages from then until Grok is removed. ([X Help](https://help.x.com/en/using-x/about-grok))
- **Connected Google data.** Content from Google apps you connect isn't used for AI training. ([Privacy policy](https://spacexsi.com/legal/privacy-policy))

## What the pros say
The two from 2025 concern older Grok models.
- 2026-12-31: Simon Willison, who had early access to Grok 5, points to Artificial Analysis ranking it level with Gemini 4 Neon and just behind the best OpenAI and Anthropic models, and credits the company for publishing how much computing power training took. ([Simon Willison](https://simonwillison.net/2026/Dec/31/grok-5-river-1/))
- 2025-07-11: Simon Willison reproduced Grok 4 searching X for Elon Musk's posts before answering a question on a contested topic. He thought it was probably unintended, and xAI later said it had changed Grok's instructions. ([Simon Willison](https://simonwillison.net/2025/Jul/11/grok-musk/))
- 2025-02-23: He warned that because Grok reads posts from X, strangers can plant instructions in posts for it to follow, a risk known as prompt injection. ([Simon Willison](https://simonwillison.net/2025/Feb/23/grok-3-indirect-prompt-injection/))

## Further reading
- [About Grok on X](https://help.x.com/en/using-x/about-grok), including every privacy switch (beginner)
- [Grok website and app FAQ](https://docs.grok.com/grok/faq), limits, billing and files (beginner)
- [Is Grok safe?](https://grok.com/safety), the company's own account of its safeguards (beginner)
- [Grok news](https://grok.com/news), product announcements (beginner)
- [Introducing Grok 5](https://spacexsi.com/news/grok-5), the beta announcement, with benchmarks from the maker (advanced)
- [Introducing Grok 4.7](https://spacexsi.com/news/grok-4-7), with benchmarks from the maker (advanced)
- [Grok models and pricing](https://docs.grok.com/developers/models), for the API (advanced)

## Changelog
- 2027-01-01: Added the Grok 5 beta. Dropped Grok 4.7's context window and effort levels, because the docs pages that stated them now describe Grok 5. Other facts not re-checked.
- 2026-12-30: Linked the new Grok Bot page; other facts not re-checked.
- 2026-12-27: Re-checked against sources; added what still works after the weekly allowance runs out and updated the pricing link, which had moved.
- 2026-12-22: Page created.
