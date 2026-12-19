# Claude Code
Last checked: 2026-12-19 · Level: everyone → builders

## In plain English
Claude Code is Anthropic's coding agent. You describe what you want in plain English, and it reads your project, writes code, runs it, and fixes what breaks, asking before anything risky. It started in the terminal and now also runs in VS Code, the Claude desktop app, on the web and on scheduled cloud runs.

## When you'd use it
- Building a small tool or website without writing every line yourself.
- Fixing a bug: describe it, and let it find the cause and test the fix.
- Running routine jobs on a schedule, like a weekly report or dependency check.

## What it's good and bad at
- **Works where you work.** Terminal, VS Code, the desktop app (with SSH sessions generally available since 2026-12-15), and the web. ([Claude changelog](https://claude.com/changelog))
- **Voice.** Voice conversations in Claude Code are in beta since 2026-12-15. ([Claude changelog](https://claude.com/changelog))
- **Many agents at once.** It runs sub-agents in parallel; the default limit rose from 20 to 64 in version 2.1.349. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Permissions.** It asks before risky steps, with an "auto" mode that lets a classifier decide routine ones. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Ships very often**, sometimes several versions a week, so behaviour changes. Check the changelog when something feels different. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))

## Going deeper
- **MCP events (beta).** Claude Code can subscribe to events from MCP servers, so a tool can wake it, not only answer it (2.1.349). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), [Claude changelog](https://claude.com/changelog))
- **Built-in API docs plugin.** A "Claude Platform" plugin searches the Claude API docs while you build (2.1.349). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Stacked reviews and finer permissions.** `/code-review --stack` reviews a branch and the branches beneath it in one run, and permission rules can now allow, ask or deny one parameter of an MCP tool, such as which repo it may touch (2.1.352, 2026-12-17). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Auto mode change.** Anthropic says auto mode changes on 2027-02-16; update Claude Code and check any gateway you use before then to keep it working. ([Claude changelog](https://claude.com/changelog))
- **Skills and plugins** package reusable instructions, and MCP servers can ship skills too (generally available in 2.1.353, 2026-12-18); popular public sets include Garry Tan's [gstack](https://github.com/garrytan/gstack) and Matt Pocock's [skills](https://github.com/mattpocock/skills).
- **Context.** Long sessions compact automatically and sub-agents keep their own context. See [Context](../engineering/context.md). ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))

## What the pros say
- 2026-01-27: Karpathy said he went from about 80% hand-written code to about 80% agent-written in a month, calling it the biggest change to his coding workflow in about two decades. ([The Decoder](https://the-decoder.com/former-tesla-ai-chief-andrej-karpathy-now-codes-mostly-in-english-just-three-months-after-calling-ai-agents-useless/))
- 2026-03-12: Garry Tan open-sourced gstack, his Claude Code setup of role-based skills (CEO, engineer, reviewer). Critics called it "a bunch of prompts". ([TechCrunch](https://www.techcrunch.com/2026/03/17/why-garry-tans-claude-code-setup-has-gotten-so-much-love-and-hate/))
- 2026-09-17: Matt Pocock: agents handle tactical coding so engineers can focus on design; build with "tracer bullets" end to end rather than layer by layer. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock))

## Further reading
- [Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) (advanced)
- [Claude changelog](https://claude.com/changelog) (beginner)
- [gstack](https://github.com/garrytan/gstack) and [mattpocock/skills](https://github.com/mattpocock/skills), public skill sets (advanced)

## Changelog
- 2026-12-19: Added MCP server skills (2.1.353) and the 2027-02-16 auto mode change.
- 2026-12-18: Refreshed against sources; added 2.1.352 review and permission changes.
- 2026-12-16: Page created.
