# Sources

The tier decides what a source can be cited for. See [CLAUDE.md](CLAUDE.md).

Last verified: 2026-12-16. Cartographer re-checks every URL weekly and flags any that fail in its PR.

## Tier 1: first-party (weekly)

Cited for what shipped and what a product does.

| Platform | Source | Feeds region |
| --- | --- | --- |
| Claude apps, Cowork, Duet, Claude Code | [Claude changelog](https://claude.com/changelog), [RSS](https://claude.com/changelog/rss.xml) | tools, agents |
| Claude API and models | [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) | models, engineering |
| Claude Code | [CHANGELOG.md](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), [releases feed](https://github.com/anthropics/claude-code/releases.atom) | agents |
| Anthropic | [News](https://www.anthropic.com/news), [Engineering blog](https://www.anthropic.com/engineering) | engineering, models |
| Claude docs | [Prompt engineering](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview) | engineering |
| ChatGPT, Codex | [ChatGPT and Codex changelog](https://learn.chatgpt.com/docs/changelog), [Codex releases](https://github.com/openai/codex/releases.atom) | tools, agents |
| OpenAI | [News](https://openai.com/news/), [API docs: prompting](https://developers.openai.com/api/docs/guides/prompt-engineering) | models, engineering |
| Gemini app | [Gemini release notes](https://gemini.google/release-notes/) | tools, agents |
| Gemini API | [Gemini API changelog](https://ai.google.dev/gemini-api/docs/changelog) (agent fetches served a copy from 2026-11; check the blog feed below too), [pricing](https://aistudio.google.com/docs/pricing) (moved from ai.google.dev) | models |
| Google models | [Google blog: Gemini models](https://blog.google/innovation-and-ai/models-and-research/gemini-models/), [RSS](https://blog.google/innovation-and-ai/models-and-research/gemini-models/rss/), [December 2026 recap](https://blog.google/innovation-and-ai/technology/ai/google-ai-updates-december-2026/) (monthly; catches launches the feed misses) | models, tools |
| Gemini CLI | [Releases feed](https://github.com/google-gemini/gemini-cli/releases.atom) | agents |
| Grok, Grok Build, Grok Bot | [Grok news](https://grok.com/news) (the active product feed; fetched copies can be a day behind), [Grok app changelog](https://grok.com/release-notes), [Grok Bot docs](https://docs.grok.com/grok-bot/overview) | tools, agents |
| xAI models, Grok API | [xAI news](https://spacexsi.com/news) (moved from x.ai/news; model launches land here, such as Grok 5 on 2026-12-31), [Grok API release notes](https://docs.grok.com/developers/release-notes) | tools, models |
| Meta AI, Muse | [Meta newsroom](https://about.fb.com/news/), [Meta AI Research](https://research.meta.ai/) (the active model feed), [Muse Code changelog](https://dev.meta.ai/docs/muse-code/changelog), [Meta Model API pricing](https://dev.meta.ai/docs/pricing-rate-limits), [Muse Help Center](https://meta.com/help/artificial-intelligence/1303670544995562), [Meta AI blog](https://ai.meta.com/blog/) (no posts since 2026-07) | tools, agents, models |
| GitHub Copilot | [GitHub changelog, Copilot label](https://blog.github.com/changelog/label/copilot/) (the unfiltered page can be served days old), [Copilot docs](https://docs.github.com/en/copilot) ([source files](https://github.com/github/docs/tree/main/content/copilot), newer than fetched copies) | tools, agents |

## Tier 2: practitioners (weekly)

Cited for what the pros say, with the date.

| Who | Where |
| --- | --- |
| Andrej Karpathy | [GitHub](https://github.com/karpathy), [his blog](https://karpathy.bearblog.dev/blog/) and YouTube channel |
| Garry Tan | [gstack](https://github.com/garrytan/gstack), YC and personal YouTube |
| Matt Pocock | [AI Hero posts](https://www.aihero.dev/posts) (dated; the home page is not), [skills](https://github.com/mattpocock/skills), YouTube |
| Lauren Tan | [GitHub (poteto)](https://github.com/poteto), talks |
| Simon Willison | [Weblog](https://simonwillison.net/) |
| Hamel Husain | [hamel.dev](https://hamel.dev/) (evals) |
| Latent Space | [Podcast and newsletter](https://www.latent.space/) |

Read through RSS or Atom where available: GitHub `/releases.atom` and `/commits.atom`, YouTube channel feeds, blog and podcast feeds.

## Tier 3: discovery and benchmarks (monthly)

Never cited for a product claim. Benchmarks may be cited with a date.

- [Hugging Face daily papers](https://huggingface.co/papers)
- [LMArena](https://lmarena.ai/), [Artificial Analysis](https://artificialanalysis.ai/)
- [Hacker News](https://news.ycombinator.com/)
- Reputable tech press (The Verge, TechCrunch, Axios, VentureBeat) to find announcements
- Tyler's picks from the Notion database "Playbook picks"

## Not read

- X and Instagram directly. X needs a paid API; social content arrives only through Tyler's picks, in his words.
