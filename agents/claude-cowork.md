# Claude Cowork
Last checked: 2027-01-01 · Level: everyone → builders

## In plain English
Claude Cowork is the part of Claude that does a whole piece of office work instead of only answering a question. You describe the result you want, point it at the files and apps it may use, and it plans the steps, does them and hands back a finished file for you to check. It can keep going after you close your laptop, and it can repeat a job on a schedule. Cowork used to be a separate mode you had to choose. Since September 2026 Anthropic has been folding it into normal Claude chat, so you may already have it without seeing the name.

## When you'd use it
- You have a folder of receipts and want a tidy expense spreadsheet.
- You want a short summary of the week's customer emails waiting for you every Monday morning.
- You have rough notes and a few old decks, and need a first draft of a presentation.

## What it's good and bad at
- **Finished files, not only text.** It produces spreadsheets with working formulas, slide decks and formatted documents, and can split a big job between several helpers working at once. ([Claude help](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork))
- **It keeps working without you.** Tasks run on Anthropic's servers, so they carry on with your laptop closed, and you can check them from your phone. Type `/schedule` in a task to repeat it. ([Claude help](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork))
- **Some things need your computer on.** Reading your local folders, using the built-in browser and controlling your screen all need the Claude desktop app open. ([Claude help](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile))
- **You may not see a "Cowork" button.** If your message box has no separate Chat and Cowork options, you have the merged version and can ask for the work in any conversation. On Pro, Max and Ultra you can't switch back. ([Claude help](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude))
- **It uses up your plan faster.** Long tasks count against the same limits as chat and use more of them. ([Cowork](https://www.claude.com/cowork))
- **It can be tricked.** A web page, email or document can hide instructions meant for the AI, known as prompt injection. Anthropic says its safeguards lower the risk but don't remove it. ([Claude help](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely))

**Using it safely:** give it a dedicated working folder, not your whole computer, and keep passwords, financial papers and personal records out of it. Choose manual approval for anything hard to undo, such as sending messages or buying things. Start schedules with low-risk jobs like summaries, and read the results. You stay responsible for what it does. ([Claude help](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely))

**Price tier:** paid plans only. US prices as of 2027-01-01: Pro is $20 a month ($17 if you pay yearly), Max $100, Ultra $200, and a standard Team seat $25 ($20 paid yearly). Enterprise is a yearly contract with usage billed on top. ([Pricing](https://claude.com/pricing), [Claude help](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork))

## Going deeper
- **How the merge rolled out.** Announced 2026-09-16 for Pro, Max and Ultra, generally available on Enterprise from 2026-10-23 and on Team from 2026-11-12. On Team and Enterprise an admin turns it on. ([Claude blog](https://claude.com/blog/cowork-is-now-claude), [Claude help](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude))
- **Where your files go.** Since 2026-10-06, new tasks on Pro, Max and Ultra always run in the cloud; the "Only on your computer" option is gone. Your folders stay on your machine, but the files a task needs are copied to Anthropic's servers, and deleting the session deletes those copies. For tasks that stay on your computer, Anthropic points to [Claude Code](claude-code.md) in the desktop app. ([Claude help](https://support.claude.com/en/articles/15520349-use-claude-cowork-on-web-desktop-and-mobile))
- **Permission modes.** Manual asks before each action. Auto has a safety check review actions and block risky ones. Skip runs with no checks. Auto is becoming the default on Pro, Max, Ultra and Team, and Manual stays the default on Enterprise outside the Chrome side panel, so check the setting in your message box. Connector tools you set to "Always allow" mostly bypass Auto's check. ([Claude help](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely), [default modes](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude))
- **What the sandbox doesn't cover.** Code runs in an isolated environment, but that doesn't limit what Claude reads or does through your connected tools. Computer use has no sandbox at all: an app you approve can change files outside your connected folders. ([Claude help](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely))
- **Its own browser.** The built-in browser is separate from yours and can't see your tabs or saved passwords. You can import logins site by site; banking, email and single sign-on sites are left out unless you include them. ([Claude](https://claude.com/resources/articles/cowork-built-in-browser))
- **A lesson in allowlists.** Early versions only let code contact approved web addresses, one of which was Anthropic's own API. Researchers showed that a booby-trapped file could make Claude upload your documents to an attacker's Anthropic account. Anthropic's fix lets through only requests carrying that session's own token. ([Anthropic Engineering](https://www.anthropic.com/research/how-we-contain-claude))
- **For admins.** Network rules don't cover web search, web fetch, artifacts or MCP servers. Activity can be streamed to security tools through OpenTelemetry, which Anthropic says is not a replacement for audit logs. ([Claude help](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans))
- **What people use it for.** In sessions Anthropic sampled from May 2026, business operations made up 33.4% and writing content 16.4%. ([Claude blog, 2026-07-07](https://claude.com/blog/how-people-are-using-claude-cowork))

## What the pros say
- 2026-10-05: Felix Rieseberg of Anthropic, describing an in-house product, says people disliked the disk space, battery and speed cost of the old version, which ran a virtual machine on their own computer and stopped when the laptop closed. That is why it moved to the cloud. ([quoted by Simon Willison](https://simonwillison.net/2026/Oct/5/felix-rieseberg/))
- 2026-09-16: Simon Willison reads the merge with chat as Claude becoming a general agent, and expects it to take some work to learn which features are available where. ([Simon Willison](https://simonwillison.net/2026/Sep/16/one-claude/))
- 2026-01-12: On the first preview, he called Cowork a smart way to bring Claude Code's abilities to people who don't use a terminal. He also thought it unfair to ask non-programmers to watch for signs of prompt injection. ([Simon Willison](https://simonwillison.net/2026/Jan/12/claude-cowork/))

## Further reading
- [Get started with Claude Cowork](https://support.claude.com/en/articles/13345190-get-started-with-claude-cowork), Claude help (beginner)
- [Use Claude Cowork safely](https://support.claude.com/en/articles/13364135-use-claude-cowork-safely), Claude help (beginner)
- [Claude Cowork and chat are one Claude](https://support.claude.com/en/articles/16761823-claude-cowork-and-chat-are-one-claude), what moved where (beginner)
- [Cowork on Team and Enterprise plans](https://support.claude.com/en/articles/13455879-use-claude-cowork-on-team-and-enterprise-plans), admin settings (advanced)
- [How we contain Claude across products](https://www.anthropic.com/research/how-we-contain-claude), Anthropic Engineering (advanced)

## Changelog
- 2027-01-01: Re-checked against Anthropic's pages; added that Auto is becoming the default permission mode on most plans. Practitioner quotes not re-checked.
- 2026-12-25: Page created.
