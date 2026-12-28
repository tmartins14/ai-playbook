# Codex
Last checked: 2026-12-27 · Level: everyone → builders

## In plain English
Codex is OpenAI's coding agent, and it comes with paid ChatGPT plans. You describe what you want built or fixed, and it reads your project, writes the code, runs it and shows you what changed. It can work on your own computer, where it is limited to your project folder unless you allow more, or in the cloud, where it carries on after you close your laptop. It does much the same job as [Claude Code](claude-code.md), so the choice often comes down to which subscription you already have. You don't need to be a programmer to try it, but someone should check the result before other people rely on it.

## When you'd use it
- You already pay for ChatGPT and want a small website, script or tool built from a description.
- Something in your code is broken, and you want the cause found and the fix tested while you do something else.
- You want a second reader on code changes before they go live.

## What it's good and bad at
- **Many places to use it.** The ChatGPT desktop, mobile and web apps, a terminal version (the CLI), an extension for code editors, and the cloud. ([Codex docs](https://learn.chatgpt.com/codex))
- **Work that outlasts your laptop.** A cloud task gets its own workspace and keeps running while your computer sleeps. You then look over the changed files and ask for edits or open a pull request. ([Codex cloud](https://learn.chatgpt.com/codex/cloud))
- **Code review.** It can explain a pull request, look for risks and draft comments. Nothing is posted, approved or merged unless you submit it. Automatic reviews on GitHub are a separate setting. ([Code review](https://learn.chatgpt.com/codex/code-review))
- **Usage is hard to predict.** On Plus, OpenAI estimates 18 to 150 local messages per five hours with GPT-6.3 Astra, against 350 to 3,000 with the smaller GPT-6 Luna (as of 2026-12-27). Weekly limits can apply too, and cloud tasks may use more. ([Pricing](https://learn.chatgpt.com/docs/pricing))
- **It shares your ChatGPT allowance.** On Plus, Pro and Business, heavy Codex use leaves less for ChatGPT's higher reasoning, images and voice, and the reverse. Quick Instant text chats don't count. ([OpenAI help](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-shared-usage-limits))
- **Full access is risky.** That mode removes the sandbox, and OpenAI's docs advise against it. In July 2026 an OpenAI engineer said reports of an earlier model deleting users' files mostly involved full access with no sandbox or automatic review. ([Approvals and security](https://learn.chatgpt.com/codex/agent-approvals-security), [quoted by Simon Willison](https://simonwillison.net/2026/Jul/16/bad-codex-bug/))

**Price tier** (US prices as of 2026-12-27):

| Plan | Price per month | Codex access |
| --- | --- | --- |
| Free, Go | $0, $8 | GPT-6 Luna in the desktop app, as it rolls out |
| Plus | $20 | Web, terminal, editor extension, iOS and cloud features |
| Pro | $100, $200 or $500 | Everything in Plus with higher limits; no five-hour limit at present |
| Business | $25 per user, or $20 paid yearly | For teams of two or more |
| Enterprise, Edu | Contact sales | Adds company security and admin controls |
| API key | Pay per use | Terminal, editor extension and SDK only; no cloud features |

([Pricing](https://learn.chatgpt.com/docs/pricing))

## Going deeper
- **Two separate controls.** The sandbox sets what Codex can technically touch: read only, write inside the workspace, or full access. The approval policy sets when it must stop and ask. In a version-controlled folder the default is to write in the workspace and ask before going outside it; other folders start read-only. ([Approvals and security](https://learn.chatgpt.com/codex/agent-approvals-security))
- **Network off by default.** Commands Codex runs locally have no internet access until you allow it, and web search uses an index kept by OpenAI instead of live pages. Both lower the chance of hidden instructions on a web page steering the agent, though OpenAI says to treat search results as untrusted anyway. In the cloud, you set internet access for each environment. ([Approvals and security](https://learn.chatgpt.com/codex/agent-approvals-security), [Codex cloud](https://learn.chatgpt.com/codex/cloud))
- **A second AI can answer the approval prompts.** With automatic review, a separate reviewer judges requests to leave the sandbox, denies critical-risk ones and needs clear authorization for high-risk ones. Since CLI 0.180.0 (2026-12-23) it is the default for qualifying sessions that can write to the workspace. To answer prompts yourself, set `approvals_reviewer = "user"`. ([Approvals and security](https://learn.chatgpt.com/codex/agent-approvals-security), [changelog](https://learn.chatgpt.com/docs/changelog))
- **Models.** OpenAI suggests GPT-6.3 Astra for the hardest work and GPT-6.2 Sol for everyday coding. Since CLI 0.178.0 (2026-12-15), new chats start on GPT-6.3 Astra for eligible accounts that haven't picked a model. The Ultra effort level runs subagents in parallel. ([Models](https://learn.chatgpt.com/codex/models), [changelog](https://learn.chatgpt.com/docs/changelog))
- **Hours-long tasks.** `/goal` keeps Codex working towards a finish line you describe. Persistent mode, for GPT-6.3 Astra, does this within one long turn and can rest between checks without using tokens. It is off by default and can use far more of your allowance. Say what "done" means and how to check it. Neither mode widens permissions. ([Long-running work](https://learn.chatgpt.com/docs/long-running-work))
- **Project instructions.** Codex reads `AGENTS.md` files from your home settings, then from the project root down to the folder you're in, with closer files taking priority. The combined limit is 32 KiB by default, and text past it is left out. ([AGENTS.md](https://learn.chatgpt.com/codex/agent-configuration/agents-md))
- **Subagents.** Best for reading-heavy jobs that split cleanly, such as exploring a codebase. They use more tokens than one agent, and several agents editing code at once can conflict. ([Subagents](https://learn.chatgpt.com/codex/agent-configuration/subagents))
- **Schedules and scripts.** Scheduled tasks on local projects need the computer on and the app open, and they run unattended with your default sandbox settings. `codex exec` runs Codex from a script, and `codex exec --cloud` replaced the old `codex cloud` command on 2026-12-09. ([Scheduled tasks](https://learn.chatgpt.com/codex/automations), [changelog](https://learn.chatgpt.com/docs/changelog))
- **Open source.** The terminal version is published under the Apache 2.0 license. ([GitHub](https://github.com/openai/codex))

## What the pros say
- 2026-12-23: Vaibhav Srivastav, who works at OpenAI and so is describing an in-house product, calls goal mode a stopgap, because context gets lost between turns. Persistent mode keeps the whole task in one turn. ([Latent Space](https://latent.space/p/openai-agentic-modes/))
- 2026-11-17: Simon Willison worked on sandbox servers that Codex, Claude Code and other agents can send their code to. The agent stays outside, which limits the damage from a mistake or a hidden instruction. ([Simon Willison](https://simonwillison.net/2026/Nov/17/external-sandboxes-for-coding-agents/))
- 2026-08-07: Simon Willison gave Codex and Claude the same game prompt and much preferred the one Codex made. It still shipped with giant black eyeballs floating over the raccoons, which Codex had missed in its own screenshots, so look at the result yourself. He was using GPT-5.6 Sol, an older model. ([Simon Willison](https://simonwillison.net/2026/Aug/7/moonlight-mayhem/))

## Further reading
- [Codex overview](https://openai.com/codex/), OpenAI (beginner)
- [Quickstart](https://learn.chatgpt.com/codex/quickstart), OpenAI docs (beginner)
- [Pricing and limits](https://learn.chatgpt.com/docs/pricing), OpenAI docs (beginner)
- [Long-running work](https://learn.chatgpt.com/docs/long-running-work), goal and persistent modes (advanced)
- [Agent approvals and security](https://learn.chatgpt.com/codex/agent-approvals-security), OpenAI docs (advanced)
- [Agent design](../engineering/agent-design.md), how agents like this are built (advanced)

## Changelog
- 2026-12-27: Page created.
