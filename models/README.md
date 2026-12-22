# Models and use cases
Last checked: 2026-12-21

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
| Gemini 3.8 Flash | Google | Fast software and agent workflows | see source | 2026-09-02 | [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog) |
| Grok 4.7 | xAI | Long coding tasks, documents and other office work | from $2 / $6 | 2026-09-21 | [xAI](https://spacexsi.com/news/grok-4-7) |
| Muse Spark | Meta | Small, fast model behind Meta AI; API in private preview | n/a | 2026-04-08 | [Meta](https://about.fb.com/news/2026/04/introducing-muse-spark-one-meta-superintelligence-labs-first-model-built-to-prioritize-people/) |

"see source" means the price isn't on the page checked; Cartographer fills these from each lab's pricing page.

## Which model for which job

- **Everyday chat, writing, summaries:** the app's default. Switching rarely beats a better prompt. ([Prompting](../engineering/prompting.md))
- **Hard problems, long agent tasks:** the top tier (Fable or Opus, Astra, Carbon or Argon), with thinking or reasoning turned on. ([Claude release notes](https://platform.claude.com/docs/en/release-notes/overview), [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/))
- **High volume or speed:** the small tier (Haiku, Flash, Gemini Helium). ([Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog), [Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/))

## Compare them yourself
- [LMArena](https://lmarena.ai/): people vote blind between two answers.
- [Artificial Analysis](https://artificialanalysis.ai/): quality, speed and price side by side.

## Changelog
- 2026-12-21: Claude Opus 5.6 and Sonnet 5.6 replace the 5.5 models; added Gemini 4 Carbon; filled the Gemini 4 Argon price (introductory pricing for both ended 2026-11-30); Grok 4.7 replaces Grok 4.6.
- 2026-12-21: Added Gemini Helium, Gemini 4 Hydrogen and Gemini 4 Neon from Google's announcements (prices as of 2026-12-21). Gemini 4 Carbon still to add: no date or price found yet.
- 2026-12-20: Refreshed against the Claude models page: filled Opus, Sonnet and Haiku 5.5 prices (as of 2026-12-20), updated Claude "best for" lines; confirmed Gemini 4 Argon and 3.8 Flash are still current on the Gemini models page.
- 2026-12-16: Page created.
