# Models and use cases
Last checked: 2026-12-16

A model is the AI "brain" behind an app. Apps often let you choose one: bigger models are smarter and slower; smaller ones are fast and cheap. Most people can leave the app's default alone.

## Current flagship and notable models

| Model | Maker | Best for | API price (input / output per million tokens) | Released | Source |
| --- | --- | --- | --- | --- | --- |
| GPT-6.3 Astra | OpenAI | Coding, design, professional work; audio and video; hours-long tasks | $8 / $40 | 2026-12-11 | [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/) |
| Claude Fable 5.2 | Anthropic | Anthropic's newest model | $8 / $40 | 2026-11-09 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Claude Opus 5.5 | Anthropic | Hardest reasoning and agent work | see source | 2026-09-22 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Claude Sonnet 5.5 | Anthropic | Everyday balance of quality and speed | see source | 2026-09-28 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Claude Haiku 5.5 | Anthropic | Fast, cheap, high volume | see source | 2026-10-07 | [Claude release notes](https://platform.claude.com/docs/en/release-notes/overview) |
| Gemini 4 Argon | Google | Complex coding, agents, math and science | see source | 2026-10-13 | [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog) |
| Gemini 3.8 Flash | Google | Fast software and agent workflows | see source | 2026-09-02 | [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog) |
| Grok 4.6 | xAI | Long-running agent tasks, research, apps | $2 / $6 | 2026-08-12 | [xAI](https://spacexsi.com/news/grok-4-6) |
| Muse Spark | Meta | Small, fast model behind Meta AI; API in private preview | n/a | 2026-04-08 | [Meta](https://about.fb.com/news/2026/04/introducing-muse-spark-one-meta-superintelligence-labs-first-model-built-to-prioritize-people/) |

"see source" means the price isn't on the page checked; Cartographer fills these from each lab's pricing page.

## Which model for which job

- **Everyday chat, writing, summaries:** the app's default. Switching rarely beats a better prompt. ([Prompting](../engineering/prompting.md))
- **Hard problems, long agent tasks:** the top tier (Opus, Astra, Argon), with thinking or reasoning turned on. ([Claude release notes](https://platform.claude.com/docs/en/release-notes/overview), [OpenAI](https://openai.com/index/introducing-gpt-6-3-astra/))
- **High volume or speed:** the small tier (Haiku, Flash). ([Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog))

## Compare them yourself
- [LMArena](https://lmarena.ai/): people vote blind between two answers.
- [Artificial Analysis](https://artificialanalysis.ai/): quality, speed and price side by side.

## Changelog
- 2026-12-16: Page created.
