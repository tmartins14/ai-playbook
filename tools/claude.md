# Claude
Last checked: 2026-12-26 · Level: everyone → builders

## In plain English
Claude is Anthropic's AI assistant. You can chat with it on the web, on desktop and on your phone, give it files, and have it write, summarise, analyse and code. Paid plans add agents that work on tasks for you, such as Cowork and Duet.

## When you'd use it
- Drafting and editing long documents, emails and reports.
- Making sense of a PDF, a contract or a spreadsheet.
- Building slides, documents or small apps without coding.

## What it's good and bad at
- **The Claude family.** Claude is a set of apps on one account: chat, [Cowork](../agents/claude-cowork.md) for multi-step office work (merging into chat since 2026-09-16, so you may not see it as a separate option), [Duet](../agents/claude-duet.md) as a proactive personal agent, and [Claude Code](../agents/claude-code.md) for software. ([Cowork](https://www.claude.com/cowork), [Cowork and chat merge](https://claude.com/blog/cowork-is-now-claude), [Duet](https://www.claude.com/resources/articles/claude-duet))
- **Office work.** Claude for Microsoft 365 works inside Word and PowerPoint; in December 2026 PowerPoint gained parallel slide building and Word a single list of redlines. ([Claude changelog](https://claude.com/changelog))
- **Design and slides** are built into Claude itself since 2026-12-14; the separate Claude Design site closed. ([Claude changelog](https://claude.com/changelog))
- **Sheets, whiteboards and motion.** Claude Sheets (trackers, budgets, models you edit together) and Claude Whiteboards are generally available, and Claude Motion animates charts and text on Team and Enterprise (all 2026-12-17). ([Claude changelog](https://claude.com/changelog))
- **3D models.** Claude 3D Builds (beta on Pro, Max and Ultra since 2026-12-21) turns a description, photo or sketch into a 3D model you can export for 3D printing. Its stress test is only an early estimate, so test anything safety-related in real life. ([Claude changelog](https://claude.com/changelog/design-3d-parts-in-claude))
- **Plans.** Agent features come with paid plans: Cowork is in Pro, Max, Ultra, Team and Enterprise; Duet in Pro, Max, Ultra and Team. ([Cowork](https://www.claude.com/cowork), [Duet](https://www.claude.com/resources/articles/claude-duet))
- **Limits.** Agent work counts against your plan's usage limits, and Duet isn't yet available in the EEA, UK or Switzerland (as of 2026-12-26). ([Duet](https://www.claude.com/resources/articles/claude-duet))

## Going deeper
- **Models.** Current models are Claude Opus 5.6 and Sonnet 5.6 (both launched 2026-12-21), Haiku 5.5, and Fable 5.2 (launched 2026-11-09). Paid plans get both 5.6 models; the Free plan uses Sonnet 5.6. See [Models](../models/README.md). ([Anthropic](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6), [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview))
- **Moving an app to the 5.6 models.** Structured outputs no longer guarantee a schema match, thinking can't be turned off, and Opus 5.6 requires data retention by default. ([Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview))
- **For developers.** The Claude API added async tools (2026-12-09), OpenTelemetry export (generally available 2026-12-16) and a Rust SDK in beta. ([Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview))
- **Files and connectors.** Claude can send your files to supported connected apps and save files from them (generally available 2026-12-18). ([Claude changelog](https://claude.com/changelog))
- **Projects that talk to each other.** One Claude project can message another, for example to ask a question and get the answer back (beta on Pro, Max and Ultra since 2026-12-22). You approve it the first time and can turn it off per project. ([Claude changelog](https://claude.com/changelog/projects-can-message-each-other))
- **Browser tasks.** Claude's cloud browser can save a login for later visits, and takes PINs and API keys in a secure form rather than the chat (2026-12-18). ([Claude changelog](https://claude.com/changelog))
- **For companies.** On Claude Enterprise, MCP tunnels let Claude reach MCP servers inside a private network (generally available 2026-12-16). ([Claude changelog](https://claude.com/changelog/mcp-tunnels-is-generally-available))
- **Retirements.** Claude Sonnet 4.5 was retired on 2026-11-30; Opus 4.5 retires on 2027-01-22. ([Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview))

## What the pros say
- 2026-12-21: Simon Willison thinks Sonnet 5.6 is now the strongest model people can use for free, though he had not used it much yet. He is critical of Anthropic's new limits on using Claude for AI research. ([Simon Willison](https://simonwillison.net/2026/Dec/21/claude-5-6/))
- See [From the pros](../pros/) for how Karpathy, Garry Tan, Matt Pocock and Lauren Tan work with Claude and other agents. ([gstack](https://github.com/garrytan/gstack), [skills](https://github.com/mattpocock/skills))

## Further reading
- [Claude changelog](https://claude.com/changelog), every product update (beginner)
- [Best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering) (beginner)
- [Claude Platform release notes](https://platform.claude.com/docs/en/release-notes/overview) (advanced)

## Changelog
- 2026-12-26: Linked the new Claude Duet page and rechecked Duet availability.
- 2026-12-25: Noted that Cowork and chat are merging; linked the new Cowork page.
- 2026-12-22: Added project messaging and Simon Willison's first take on the 5.6 models.
- 2026-12-21: Added Opus 5.6, Sonnet 5.6 and 3D Builds.
- 2026-12-21: Refreshed against sources (models, API dates and retirements confirmed); added file transfer with connectors.
- 2026-12-19: Added saved logins and secure entry for browser tasks.
- 2026-12-18: Added Sheets, Whiteboards and Motion (generally available 2026-12-17).
- 2026-12-17: Added Enterprise MCP tunnels.
- 2026-12-16: Page created.
