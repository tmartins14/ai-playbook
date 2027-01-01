# GitHub Copilot
Last checked: 2026-12-31 · Level: everyone → builders

## In plain English
GitHub Copilot is an AI helper for people who write software. It suggests the next lines as you type, answers questions about your code, and can take on a whole task and hand back the finished change for you to check. It works inside popular code editors, in its own desktop app, in the terminal and on GitHub, the website where many teams keep their code. There is a free version, and paid plans buy more AI use and stronger models. If you don't write code, you probably want a different app: Microsoft's other Copilot products, for email, documents and general questions, are separate things with a similar name.

## When you'd use it
- You're learning to code and want an explanation of an error without leaving your editor.
- You have a small, well-described bug and want an AI to fix it in the background while you do something else.
- Your team already keeps its code on GitHub and wants a first review of each change before a person looks.

## What it's good and bad at
- **It's where the code is.** Copilot runs in editors such as VS Code, JetBrains and Xcode, on GitHub's website and mobile app, in the terminal, and in a desktop app for Mac, Windows and Linux. ([GitHub docs](https://docs.github.com/en/copilot/get-started/where-to-use-github-copilot), [desktop app, 2026-07-07](https://blog.github.com/changelog/2026-07-07-github-copilot-app-available-to-all/))
- **You can hand off a task.** Assign Copilot an issue and it researches the code, makes the change on its own branch and can open a pull request for you to review. ([GitHub docs](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github))
- **Many makers' models in one place.** Paid plans offer models from OpenAI, Anthropic, Google, xAI and others. Claude Opus 5.6 needs Pro+ or higher; Sonnet 5.6 is on Pro too. ([GitHub docs](https://docs.github.com/en/copilot/get-started/plans))
- **Best on small, clear jobs.** GitHub suggests keeping broad refactors, vague requests and anything touching security, logins or personal data for yourself. ([GitHub docs](https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks))
- **It makes mistakes in both directions.** GitHub warns that its code review can miss real problems and flag ones that don't exist, so it adds to a human review and doesn't replace one. ([GitHub docs](https://docs.github.com/en/copilot/responsible-use/agents))
- **Your code may train AI unless you say no.** Since 2026-04-24 GitHub may use what you type and get back on the Free, Pro, Pro+ and Max plans. To stop it, set "Allow GitHub to use my data for AI model training" to Disabled in Copilot settings. Business and Enterprise accounts, and students and teachers who get Copilot through GitHub Education, aren't included. ([GitHub docs](https://docs.github.com/copilot/how-tos/manage-your-account/managing-copilot-policies-as-an-individual-subscriber))

**Price tier** (US dollars, as of 2026-12-31; one AI credit is worth $0.01):

| Plan | Price per month | AI credits per month | What you get |
| --- | --- | --- | --- |
| Free | $0 | A limited allowance | 2,000 code suggestions a month; Copilot picks the model |
| Pro | $10 | 1,500 | Unlimited code suggestions, a choice of models, code review, background tasks |
| Pro+ | $39 | 7,000 | Adds premium models such as Claude Opus |
| Max | $100 | 20,000 | The most credits, and priority access to premium models |
| Business | $19 per seat | 1,900 per person, shared | Central policies and controls |
| Enterprise | $39 per seat | 3,900 per person, shared | Business features and more credits |

Verified students get a free plan, and some teachers and open source maintainers get Pro free. Part of the credits on Pro, Pro+ and Max is a "flex" amount that GitHub can change. ([GitHub docs: plans](https://docs.github.com/en/copilot/get-started/plans), [billing](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing))

## Going deeper
- **What uses credits.** Chat, the command line tool, background tasks and third-party agents do, priced by the model and the tokens used. Code suggestions as you type don't. Credits reset on the first of the month (UTC) and don't roll over; past the limit you can upgrade, set a paid budget or wait. ([GitHub docs](https://docs.github.com/en/copilot/concepts/billing-and-usage/individuals/billing))
- **Auto and Fusion.** Auto picks a model for each task, with 10% off model costs on paid plans in chat and background tasks. Fusion goes further: at its higher effort levels it can have one model draft and another review before you see an answer. ([Auto](https://docs.github.com/en/copilot/concepts/models/auto-model-selection), [Fusion](https://docs.github.com/en/copilot/concepts/models/copilot-fusion))
- **Two places to run in the cloud.** Sessions on GitHub Actions stop at 59 minutes and change one repository. Newer cloud sandboxes can span repositories in one organization and carry on across the website, app, editor and terminal. Both work on one branch and open one pull request per task. ([GitHub docs](https://docs.github.com/en/copilot/concepts/copilot-surfaces/copilot-on-github))
- **Teach it your project.** Put build steps, tests and standards in `.github/copilot-instructions.md`. Copilot also reads `AGENTS.md`, `CLAUDE.md` and `GEMINI.md`. Write each issue like a prompt, with acceptance criteria and the files to change. ([GitHub docs](https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks))
- **Batch your feedback.** On a pull request, mention `@copilot` to ask for changes, and group comments with "Start a review" so it handles them together. ([GitHub docs](https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks))
- **Other agents inside it.** Anthropic's Claude agent and OpenAI's Codex can take on tasks through a paid Copilot plan, in public preview as of 2026-12-31. You turn them on in your settings first. ([GitHub docs](https://docs.github.com/en/copilot/concepts/agent-capabilities/about-agents/about-third-party-coding-agents))
- **Using your computer and browser.** Copilot can operate apps in cloud sessions to test its work, and since 2026-11-17 it can act in your signed-in Chrome or Edge browser. The browser feature launched as a public preview and is off by default. ([Computer use](https://blog.github.com/changelog/2026-12-15-github-copilot-computer-use-available-on-linux-and-in-the-cloud-select-an-option/), [browser use](https://blog.github.com/changelog/2026-11-17-github-copilot-app-microsoft-ignite-releases/))
- **In JetBrains.** Since 2026-12-24 the JetBrains plugin can run tasks on a schedule (preview) and start sessions on a connected remote machine. ([GitHub changelog](https://blog.github.com/changelog/2026-12-24-automations-cron-trigger-and-more-in-copilot-for-jetbrains/))

## What the pros say
- 2026-04-22: Simon Willison read GitHub's tighter limits on individual plans as a result of agents using far more computing power than the old per-request pricing assumed. He also complained that the announcement didn't make clear which of the many products named GitHub Copilot it covered. ([Simon Willison](https://simonwillison.net/2026/Apr/22/changes-to-github-copilot/))
- 2025-09-25: On the first preview of Copilot's command line tool, he called it a competent entry in a crowded field, with thin documentation. ([Simon Willison](https://simonwillison.net/2025/Sep/25/github-copilot-cli/))

## Further reading
- [Plans for GitHub Copilot](https://docs.github.com/en/copilot/get-started/plans), what each plan includes (beginner)
- [Managing your Copilot settings](https://docs.github.com/copilot/how-tos/manage-your-account/managing-copilot-policies-as-an-individual-subscriber), including the training opt-out (beginner)
- [Which Microsoft Copilot is which](https://learn.microsoft.com/en-us/microsoft-365/copilot/which-copilot-for-your-organization), if you wanted the office one (beginner)
- [Best practices for giving Copilot tasks](https://docs.github.com/copilot/how-tos/agents/copilot-coding-agent/best-practices-for-using-copilot-to-work-on-tasks), GitHub (advanced)
- [Responsible use of Copilot agents](https://docs.github.com/en/copilot/responsible-use/agents), GitHub's own list of limits (advanced)
- [GitHub changelog, Copilot label](https://blog.github.com/changelog/label/copilot/), every update (advanced)

## Changelog
- 2026-12-31: Re-checked against GitHub's docs; prices and credits unchanged. Noted that third-party agents are in preview and need turning on, and replaced a docs link that had moved.
- 2026-12-24: Page created.
