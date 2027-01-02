# AI Playbook

**A living map of AI: what the tools can do now, how to use them well, and what changed this week.**

Start here if you don't know what to ask. Every page begins in plain English and gets more technical the further down you read, so stop wherever you have what you need.

Maintained by [Tyler Martins](https://github.com/tmartins14), with agents doing the research and upkeep. Every claim links to its source, and every page shows when it was last checked.

## The map

```mermaid
flowchart LR
  you((You)) --> tools[AI tools<br/>Claude, ChatGPT, Gemini, Grok, Meta AI, Copilot]
  you --> agents[Agent tools<br/>Claude Code, Cowork, Duet, Codex, Muse, Gemini agent, Grok Bot]
  you --> eng[AI engineering<br/>prompting, context, evals, RAG]
  tools --> models[Models and use cases]
  agents --> models
  eng --> models
  pros[From the pros] --> eng
  pros --> agents
  releases[Release notes] --> tools
  releases --> agents
  releases --> models
  interesting[What I found interesting]
```

| Region | What you'll find | Start with |
| --- | --- | --- |
| [AI tools](tools/) | The everyday AI apps: what each is good at, who it's for, what it costs | [Claude](tools/claude.md), [ChatGPT](tools/chatgpt.md), [Gemini](tools/gemini.md), [Grok](tools/grok.md), [Meta AI](tools/meta-ai.md), [GitHub Copilot](tools/copilot.md) |
| [Agent tools](agents/) | AI that does multi-step work for you: coding agents, desktop agents, personal agents | [Claude Code](agents/claude-code.md), [Claude Cowork](agents/claude-cowork.md), [Claude Duet](agents/claude-duet.md), [Codex](agents/codex.md), [Muse](agents/muse.md), [Gemini agent](agents/gemini-agent.md), [Grok Bot](agents/grok-bot.md) |
| [AI engineering](engineering/) | How to get good results: prompting, context, evals, RAG, fine-tuning | [Prompting](engineering/prompting.md), [Context](engineering/context.md), [Models and effort](engineering/models-and-effort.md), [Evals](engineering/evals.md), [RAG](engineering/rag.md), [Fine-tuning](engineering/fine-tuning.md), [Agent design](engineering/agent-design.md) |
| [Models and use cases](models/) | Which model for which job, from which company, at what price | [The models table](models/README.md) |
| [From the pros](pros/) | What leading practitioners are saying and building, latest first | [Karpathy](pros/andrej-karpathy.md), [Garry Tan](pros/garry-tan.md), [Matt Pocock](pros/matt-pocock.md), [Lauren Tan](pros/lauren-tan.md), [Simon Willison](pros/simon-willison.md), [Hamel Husain](pros/hamel-husain.md) |
| [Release notes](releases/) | What shipped on each platform, week by week | [January 2027](releases/2027-01.md), [December 2026](releases/2026-12.md) |
| [What I found interesting](interesting/) | My own picks and takes. The only opinion section | [Latest](interesting/README.md) |

## I want to...

- **...pick an AI app for everyday questions** → [AI tools](tools/)
- **...get better answers from any AI** → [Prompting](engineering/prompting.md)
- **...have AI do a task for me, not just answer** → [Agent tools](agents/)
- **...hand off office work like reports, spreadsheets and decks** → [Claude Cowork](agents/claude-cowork.md)
- **...have an assistant that watches my email and calendar** → [Claude Duet](agents/claude-duet.md), [Muse](agents/muse.md), [Gemini agent](agents/gemini-agent.md) or [Grok Bot](agents/grok-bot.md)
- **...automate coding** → [Claude Code](agents/claude-code.md) or [Codex](agents/codex.md)
- **...know which model to use and what it costs** → [Models](models/README.md), then [Models and effort](engineering/models-and-effort.md)
- **...understand why an AI "forgets" or goes off track in long chats** → [Context](engineering/context.md)
- **...test whether an AI is actually doing the job** → [Evals](engineering/evals.md)
- **...have an AI answer from my own documents** → [RAG](engineering/rag.md)
- **...train a model on my own examples, or decide not to** → [Fine-tuning](engineering/fine-tuning.md)
- **...build an AI that takes actions, not just answers** → [Agent design](engineering/agent-design.md)
- **...know what changed this week** → [Release notes](releases/)
- **...hear what serious builders think** → [From the pros](pros/)

## This month

See [January 2027 release notes](releases/2027-01.md). The month has just started, so these highlights are from [December](releases/2026-12.md): xAI opened a limited beta of Grok 5, Anthropic released Claude Opus 5.6 and Sonnet 5.6, and OpenAI shipped GPT-6.3 Astra.

## Stale pages

Pages not checked for more than 60 days are listed here until they're refreshed.

- None yet.

## How this is maintained

An agent called Cartographer reads the sources in [sources.md](sources.md) every week, updates pages, and opens a pull request. Checks for sources and dead links must pass before anything merges. Rules for agents are in [CLAUDE.md](CLAUDE.md).

Found a mistake? [Open an issue](https://github.com/tmartins14/ai-playbook/issues).
