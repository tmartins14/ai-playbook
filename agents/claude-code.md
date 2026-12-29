# Claude Code
Last checked: 2026-12-28 · Level: everyone → builders

## In plain English
Claude Code is Anthropic's coding agent. You describe what you want in plain English, and it reads your project, writes code, runs it, and fixes what breaks, asking before anything risky. It started in the terminal and now also runs in VS Code, the Claude desktop app, on the web and on scheduled cloud runs.

## When you'd use it
- Building a small tool or website without writing every line yourself.
- Fixing a bug: describe it, and let it find the cause and test the fix.
- Running routine jobs on a schedule, like a weekly report or dependency check.

## What it's good and bad at
- **Works where you work.** Terminal, VS Code, the desktop app (with SSH sessions generally available since 2026-12-15), and the web. ([Claude changelog](https://claude.com/changelog))
- **Voice.** Voice conversations are in beta since 2026-12-15, on the web and desktop, for Pro, Max, Ultra and Team plans. ([Claude changelog](https://claude.com/changelog))
- **Many agents at once.** It runs sub-agents in parallel; the default limit rose from 20 to 64 in version 2.1.349, or 32 on machines with 4 GB of memory or less. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Permissions.** It asks before risky steps, with an "auto" mode that lets a classifier decide routine ones. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Ships very often**, sometimes several versions a week, so behaviour changes. Check the changelog when something feels different. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))

## Going deeper
- **Default models.** Since 2.1.354 (2026-12-21), Opus 5.6 and Sonnet 5.6 are the default Opus and Sonnet on most plans, starting at medium effort. Effort levels saved for the 5.5 models don't carry over; set yours again with `/effort`. On Enterprise an admin has to turn them on. ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **MCP events (beta).** Claude Code can subscribe to events from MCP servers, so a tool can wake it, not only answer it (2.1.349, opt-in on Pro, Max and Ultra). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md), [Claude changelog](https://claude.com/changelog))
- **Built-in API docs plugin.** A "Claude Platform" plugin searches the Claude API docs while you build (2.1.349). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Stacked reviews and finer permissions.** `/code-review --stack` reviews a branch and the branches beneath it in one run, and ask and deny rules can now target one parameter of an MCP tool, such as which repo it may touch (2.1.352, 2026-12-17). ([CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md))
- **Auto mode change.** From 2027-02-16 auto mode needs safety checks that run on Anthropic's servers. To keep it, use Claude Code 2.1.345 or later, including in scripts and CI, and make sure any gateway passes requests through unchanged. ([Claude changelog](https://claude.com/changelog/auto-mode-changes-february-16))
- **Advisor going away.** The experimental advisor, a second model that checks the first, turns off by default on 2027-01-05 for people using Anthropic's own API and apps. Ask for a subagent with a stronger model instead; for now an environment variable turns the advisor back on. ([Claude changelog](https://claude.com/changelog/claude-code-advisor-turns-off-by-default))
- **Skills and plugins** package reusable instructions, and MCP servers can ship skills too (generally available in 2.1.353, 2026-12-18); popular public sets include Garry Tan's [gstack](https://github.com/garrytan/gstack) and Matt Pocock's [skills](https://github.com/mattpocock/skills).
- **Context.** Long sessions compact automatically and sub-agents keep their own context. See [Context](../engineering/context.md). ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))

## What the pros say
- 2026-12-27: Simon Willison says relying on coding agents has made him much less tolerant of technical debt. He now has an agent restructure the code and update its tests and docs in the background, then reviews the result. ([Simon Willison](https://simonwillison.net/2026/Dec/27/hn-51072289/))
- 2026-12-26: Sholto Douglas, who works at Anthropic and so is describing an in-house product, says the 5.6 models can be too cautious about rules. The advice: regularly clear out rules the model has written for itself, and check whether it's over-applying something you mentioned in passing. ([quoted by Simon Willison](https://simonwillison.net/2026/Dec/26/sholto-douglas/))
- 2026-12-21: Boris Cherny, who leads Claude Code at Anthropic and so is describing an in-house product, says Claude now writes nearly all the code merged there, and that the hard part has moved to deciding what to build. The suggested habit: treat each agent failure as a test case and automate the fix. ([Boris Cherny](https://borischerny.com/ai/2026/12/21/software-singularity.html), via [Simon Willison](https://simonwillison.net/2026/Dec/23/boris-cherny/))
- 2026-09-17: Matt Pocock: agents handle tactical coding so engineers can focus on design; build with "tracer bullets" end to end rather than layer by layer. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock))
- 2026-03-12: Garry Tan open-sourced gstack, his Claude Code setup of role-based skills (CEO, engineer, reviewer). Critics called it "a bunch of prompts". ([TechCrunch](https://www.techcrunch.com/2026/03/17/why-garry-tans-claude-code-setup-has-gotten-so-much-love-and-hate/))
- 2026-02-26: Karpathy said coding agents "basically didn't work before December and basically work since." ([Simon Willison, 2026-02-26](https://simonwillison.net/2026/Feb/26/andrej-karpathy/))

## Further reading
- [Claude Code CHANGELOG](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md) (advanced)
- [Claude changelog](https://claude.com/changelog) (beginner)
- [gstack](https://github.com/garrytan/gstack) and [mattpocock/skills](https://github.com/mattpocock/skills), public skill sets (advanced)

## Changelog
- 2026-12-28: Re-checked against sources. Corrected the MCP parameter rules (ask and deny only), added what the auto mode change requires, and added Simon Willison and Sholto Douglas. TechCrunch's gstack article could not be opened.
- 2026-12-23: Added the advisor switch-off and Boris Cherny's essay.
- 2026-12-21: Added the 5.6 default models (2.1.354).
- 2026-12-21: Replaced a news-site citation for Karpathy (Tier 3, timing out in the link check) with Simon Willison's quote of his post.
- 2026-12-19: Added MCP server skills (2.1.353) and the 2027-02-16 auto mode change.
- 2026-12-18: Refreshed against sources; added 2.1.352 review and permission changes.
- 2026-12-16: Page created.
