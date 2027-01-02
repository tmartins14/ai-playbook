# Models and use cases
Last checked: 2026-12-30

A model is the AI "brain" behind an app. Apps often let you choose one: bigger models are smarter and slower; smaller ones are fast and cheap. Most people can leave the app's default alone.

## Current flagship and notable models

| Model | Maker | Best for | API price (input / output per million tokens) | Released | Source |
| --- | --- | --- | --- | --- | --- |
| GPT-6.3 Astra | OpenAI | Coding, design, professional work; audio and video; hours-long tasks | $8 / $40 | 2026-12-11 | [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/) |
| Claude Fable 5.2 | Anthropic | Demanding reasoning and long-horizon agent work | $8 / $40 | 2026-11-09 | [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview) |
| Claude Opus 5.6 | Anthropic | Anthropic's default pick for most work; long coding and knowledge tasks | $4 / $20 | 2026-12-21 | [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview) |
| Claude Sonnet 5.6 | Anthropic | Everyday balance of quality and speed; default on Claude's Free plan | $2 / $10 | 2026-12-21 | [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview) |
| Claude Haiku 5.5 | Anthropic | Fast, cheap, high volume | from $0.10 / $0.50 | 2026-10-07 | [Claude models](https://platform.claude.com/docs/en/about-claude/models/overview) |
| Gemini 4 Carbon | Google | Long-running agentic coding, multi-step engineering, security work | $4 / $20 | 2026-11-10 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-carbon-now-available/) |
| Gemini 4 Neon | Google | Complex coding, analysis and enterprise work where speed and cost matter | $3 / $15 | 2026-11-18 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-neon/) |
| Gemini 4 Hydrogen | Google | Google's fast "daily driver" for agent workflows and everyday tasks | $1.50 / $7.50 | 2026-11-12 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-hydrogen/) |
| Gemini Helium | Google | High-volume work, sub-agents, everyday tasks at low latency | $1.50 / $7.50 | 2026-12-18 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/) |
| Gemini 4 Argon | Google | Complex coding, agents, math and science | $4 / $20 | 2026-10-13 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-4-argon/) |
| Gemini 3.8 Flash | Google | Fast software and agent workflows | $1.50 / $7.50 | 2026-09-02 | [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/3-8-flash-and-3-8-flash-cyber/) |
| Grok 5 (limited beta) | xAI | Coding, engineering and knowledge work | $2 / $6 list; half price during the beta | 2026-12-31 | [SpaceXSI](https://spacexsi.com/news/grok-5) |
| Grok 4.7 | xAI | Long coding tasks, documents and other office work | $2 / $6 | 2026-09-21 | [xAI](https://spacexsi.com/news/grok-4-7) |
| Muse Wonder 1.0 | Meta | Meta's most capable: complex software work, long-running agents (preview) | $4 / $20 | 2026-10-12 | [Meta](https://about.fb.com/news/2026/10/introducing-muse-wonder-models/) |
| Muse Spark 1.3 | Meta | Agent and coding work at scale; the Spark family also runs Meta AI | $1.25 / $4.25 | 2026-09-02 | [Meta](https://research.meta.ai/blog/introducing-muse-spark-1-3) |
| Muse Ember 1.1 | Meta | Cheap, high-volume work and sub-agents | $0.07 / $0.35 | 2026-12-08 | [Meta](https://research.meta.ai/blog/muse-ember-1-1) |

Prices are standard API rates, as of 2026-12-30; Grok 5 and Gemini 3.8 Flash as of 2027-01-01. Meta's come from its [pricing page](https://dev.meta.ai/docs/pricing-rate-limits), last seen in a current copy on 2026-12-23.

## Which model for which job

- **Everyday chat, writing, summaries:** the app's default. Switching rarely beats a better prompt. ([Prompting](../engineering/prompting.md))
- **Hard problems, long agent tasks:** the top tier (Fable or Opus, Astra, Carbon or Argon), with thinking or reasoning turned on. ([Claude release notes](https://platform.claude.com/docs/en/release-notes/overview), [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/))
- **High volume or speed:** the small tier (Haiku, Flash, Gemini Helium, Muse Ember). ([Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog), [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), [Meta](https://research.meta.ai/blog/muse-ember-1-1))

## Compare them yourself
- [LMArena](https://lmarena.ai/): people vote blind between two answers.
- [Artificial Analysis](https://artificialanalysis.ai/): quality, speed and price side by side.

## Changelog
- 2027-01-01: Added the Grok 5 beta. Gemini 3.8 Flash moved to its full price when the introductory rate ended. Other rows not re-checked.
- 2026-12-30: Rechecked the Claude, OpenAI, Google and xAI prices against each maker's page; no price changes. The Meta pricing page came back as an October copy, so Meta's prices were not re-confirmed.
- 2026-12-23: Meta rows brought up to date: Muse Wonder, Muse Spark 1.3 and Muse Ember 1.1 replace the April Muse Spark entry. Filled the Gemini 3.8 Flash price. Rechecked the Claude, OpenAI, Google and xAI prices against each maker's page.
- 2026-12-21: Claude Opus 5.6 and Sonnet 5.6 replace the 5.5 models; added Gemini 4 Carbon; filled the Gemini 4 Argon price (introductory pricing for both ended 2026-11-30); Grok 4.7 replaces Grok 4.6.
- 2026-12-21: Added Gemini Helium, Gemini 4 Hydrogen and Gemini 4 Neon from Google's announcements (prices as of 2026-12-21). Gemini 4 Carbon still to add: no date or price found yet.
- 2026-12-20: Refreshed against the Claude models page: filled Opus, Sonnet and Haiku 5.5 prices (as of 2026-12-20), updated Claude "best for" lines; confirmed Gemini 4 Argon and 3.8 Flash are still current on the Gemini models page.
- 2026-12-16: Page created.
