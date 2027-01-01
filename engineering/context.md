# Context
Last checked: 2026-12-31 · Level: everyone → builders

## In plain English
"Context" is everything the AI can see right now: your messages, files you attached, its earlier replies, and any instructions running in the background. It has a limit, and it isn't a perfect memory. The longer a conversation gets, the more likely the AI is to lose track of something from early on. Shorter, focused conversations usually get better answers.

## When you'd use it
- A long chat starts giving worse answers: start a fresh chat with a short summary of what matters.
- You paste a 200-page PDF and ask about one clause: point it to the section, or paste only that part.
- You use a project or custom instructions feature: that text is in the context of every chat, so keep it short.

## Doing it well
1. **Treat context as a budget.** Models recall less reliably as context grows, which Anthropic calls "context rot". Include what's high-signal, leave out the rest. ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))
2. **Carry a summary, not the whole history.** Near the limit, Anthropic's agents summarise the conversation and continue in a fresh context with that summary. In a chat app you can do the same by hand: start a new chat with the key decisions and open questions. ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))
3. **Keep standing instructions minimal.** Start small, test, and add detail only where it fails. ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))
4. **Give a few varied examples, not every edge case.** ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))

## Going deeper
For builders of agents and AI features, from Anthropic's [context engineering guide](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents) (2025-09-29):
- **Prompt engineering vs context engineering.** Prompting is writing instructions; context engineering is curating everything the model sees on every call, including tools, retrieved data and history.
- **System prompt altitude.** Aim between brittle if-then rules and vague advice.
- **Tools.** Few, non-overlapping, with clear purposes and token-efficient output. If a human can't tell which tool to use, the model can't either.
- **Just-in-time retrieval.** Let agents hold references (file paths, queries, links) and load details only when needed, often mixed with some upfront loading.
- **Compaction.** Near the limit, summarise and continue. Keep decisions and open issues; drop old tool output.
- **Notes and sub-agents.** Persist notes outside the context window; hand big sub-tasks to sub-agents with clean contexts that return short summaries.

Products now build these in. Claude Code, for example, compacts long sessions automatically and runs sub-agents with their own context. ([Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))

## What the pros say
- 2026-11-14: Lauren Tan notes agents copy whatever patterns already exist in a codebase, so cleaning up old patterns is part of managing what they see. ([TeamDay](https://www.teamday.ai/ai/lauren-tan-spacexsi-grok-bot-11000-agent-prs-lint-rules))
- 2026-11-12: Matt Pocock suggests a "home repo" when work spans several repos: one place for shared skills, docs and pointers, so an agent started there can find the rest. ([AI Hero](https://www.aihero.dev/the-home-repo-pattern))
- 2026-09-17: Matt Pocock compares coding agents to the amnesiac lead in *Memento*: every session starts fresh, so the codebase and its docs must carry the context. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock))

## Further reading
- [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic (advanced)
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), Claude docs (advanced)
- [Simon Willison's weblog](https://simonwillison.net/), ongoing notes on long-context behaviour (advanced)

## Changelog
- 2026-12-31: Refreshed against sources; no changes needed.
- 2026-12-24: Refreshed against sources; no changes needed.
- 2026-12-21: Refreshed against sources; reworded the summary step to match what Anthropic's guide says; added Matt Pocock's home repo pattern.
- 2026-12-19: Refreshed against sources; no changes needed.
- 2026-12-16: Page created.
