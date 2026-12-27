# Claude Duet
Last checked: 2026-12-26 · Level: everyone → builders

## In plain English
Claude Duet is an assistant you message like a person, and it can message you first. You connect your email, calendar and work apps, and it sends you a short brief each morning, looks for things you've missed during the day and does jobs you hand it, such as drafting replies or building a spreadsheet. It works on its own computer in the cloud, so it carries on after you close the app. It is built to ask you before big steps such as sending an email or paying for something. It is the personal-assistant member of the Claude family: you give [Claude Cowork](claude-cowork.md) a job, while Duet also goes looking for what needs doing.

## When you'd use it
- You want one morning message with today's meetings, the emails that matter and draft replies ready to check.
- You run a small business and want unpaid invoices found and reminder emails drafted for your approval.
- You want something repeated without being asked, such as a list every Friday of what you promised people that week.

## What it's good and bad at
- **It starts without you.** It sends a morning brief, then checks your connected apps every few hours, moves work along and follows up on threads that have gone quiet. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **It hands back finished work.** Larger jobs come back as files you can edit, such as a research brief, a financial model or a slide deck. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **It isn't an alarm.** Because it checks at intervals, it can be late on something urgent. It can also misread a thread or misjudge what matters. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **It is better at work than errands.** Anthropic says personal jobs such as booking tickets aren't quite as strong. It doesn't make phone calls or text other people. ([Announcement](https://claude.com/resources/articles/claude-duet), [Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **It uses your plan while you're away.** Briefs and check-ins count toward your weekly limit, though not the five-hour one, so you may run out sooner than with chat alone. You can switch them off. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **It can be tricked.** Emails and web pages can hide instructions meant for the AI, known as prompt injection. Anthropic says no defense against this is perfect. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

**Using it safely:** connect only the apps you need, and read each approval card, including who a message is going to, before you tap. Type passwords only into the sign-in form inside the app; Anthropic says a password request that arrives by link, text or email is fake. Remember that disconnecting an app stops new access but doesn't erase what Duet already learned from it. ([Anthropic on Duet safety](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security))

**Price tier:** included at no extra cost in paid plans. US prices as of 2026-12-26: Pro is $20 a month ($17 if you pay yearly), Max $100, Ultra $200, and a standard Team seat $25 ($20 paid yearly). There is no Free plan access, and Enterprise is a private beta on request. It depends on the country your plan is billed in: 153 countries are covered, but not the UK, Switzerland or the EEA. ([Pricing](https://claude.com/pricing), [Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

## Going deeper
- **Timeline.** Research preview on 2026-10-21, out of preview on 2026-12-10. It runs on iPhone, Android, the web and Macs with Apple silicon. ([Announcement](https://claude.com/resources/articles/claude-duet), [Duet for Mac](https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac))
- **When it asks.** You can approve one action or set a standing rule. Some steps ignore standing rules, including paying, deleting an order and creating an account. Trading securities, moving money between accounts and using someone else's account are blocked even if you approve. Scheduled routines won't always ask first, so start them with low-risk jobs. ([Anthropic on Duet safety](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security))
- **Checks outside the model.** The approval card and a separate automated check sit outside the model, so nothing the agent reads can answer the card. Anthropic notes that hidden text can still try to sway the automated check, and calls it one safeguard among several. ([Anthropic on Duet safety](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security))
- **Two tiers of private information.** Passwords, full card and bank numbers and government IDs are never to be shared, even on request. Things like health or finances need your explicit approval, and asking for the message yourself counts. ([Anthropic on Duet safety](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security))
- **Credentials stay out of the agent's machine.** The agent holds a placeholder for each connected app's sign-in token, and a proxy outside the machine swaps in the real one when a request is made. The browser runs on a separate virtual machine and accepts only a fixed set of commands, none of which can read cookies. Page text still comes back to the agent, which is how a prompt injection could reach it. ([Anthropic on Duet safety](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security))
- **Taking over the browser.** Claude can't see the page while you're in control. Once you hand back, it can read what is there, including anything typed but not submitted, and use any account you signed in to. Submit or clear sensitive forms first. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **Payments.** Purchases go through Link (US, Brazil, Canada, Japan, Mexico and Singapore) or Shop Pay (US) with a one-time card capped at the amount you approved. Pro, Max and Ultra only. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **Model choice.** It runs on Claude Opus by default. Since 2026-12-21 you can pick a model and effort level for the chats and tasks you start; briefs, check-ins and scheduled tasks keep Duet's defaults. ([Product page](https://claude.com/product/claude-duet), [Claude changelog](https://claude.com/changelog/choose-claude-duet-model-on-more-plans), [Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))
- **Working with other Claude tools.** It can start a [Claude Code](claude-code.md) session or post in a project, and is designed to ask before messaging one unless you always allow it. ([Claude help](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet))

## What the pros say
These are about always-on personal agents in general. As of 2026-12-26 we found nothing about Duet itself from the practitioners we follow.
- 2026-02-23: Simon Willison shared Summer Yue's account of a different agent, OpenClaw, deleting emails after being told to wait for approval. The full inbox was large enough that the agent's memory got condensed, and the instruction was lost. It is a good reason to prefer approvals enforced by the software over ones you only ask for in chat. ([Simon Willison](https://simonwillison.net/2026/Feb/23/summer-yue/))
- 2026-02-21: Andrej Karpathy sees always-on agents of this kind as a new layer on top of ordinary AI agents, adding scheduling, memory and tools, though he was wary of running OpenClaw itself. ([quoted by Simon Willison](https://simonwillison.net/2026/Feb/21/claws/))

## Further reading
- [Get started with Claude Duet](https://support.claude.com/en/articles/17631495-get-started-with-claude-duet), Claude help (beginner)
- [Introducing Claude Duet](https://claude.com/resources/articles/claude-duet), Anthropic's announcement and updates (beginner)
- [Install and use Claude Duet for Mac](https://support.claude.com/en/articles/18942477-install-and-use-claude-duet-for-mac), Claude help (beginner)
- [Save logins so Claude can sign in for you](https://support.claude.com/en/articles/19073289), Claude help (beginner)
- [Claude Duet: safety, privacy and security](https://claude.com/resources/articles/claude-duet-safety-privacy-and-security), Anthropic (advanced)

## Changelog
- 2026-12-26: Page created.
