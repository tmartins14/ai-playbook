# Gemini agent
Last checked: 2026-12-29 · Level: everyone → builders

## In plain English
Gemini agent is the part of Google's Gemini app that does things for you instead of only answering. You message it in one ongoing conversation, and it can look through your Gmail and Calendar, draft replies, compare products, fill a shopping cart or put together a document while you carry on with something else. It can also message you first, with a rundown each morning and an alert when something changes, such as a delayed flight. It is built to ask before it sends an email or pays for anything. It's free, but so far only for adults with personal Google accounts in four countries. For everything else the Gemini app does, see [Gemini](../tools/gemini.md).

## When you'd use it
- Your email and calendar are already in Google, and you want one morning message with clashes, priorities and what needs a reply.
- You want a weekly summary of every email from your child's school without setting up filters.
- You're comparing a few products and want the research done, and the cart filled, before you decide.

## What it's good and bad at
- **It works across Google apps with little setup.** You turn on tasks, connect Gmail, Calendar and Drive, and start typing. If you skip connecting them, the agent chat stays read-only. ([Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **It speaks up first.** It sends a morning check-in, watches for urgent changes during the day and can track up to five things you've confirmed, such as a flight or a delivery. You can mute a topic by telling it to, or switch all of this off under Task settings. ([Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **It keeps working in the background.** Up to 15 tasks can run at once. The Activity view shows each step, and you can stop a task or take over its browser. ([Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **It asks before big steps.** You choose Don't allow, Allow once or Always allow. "Always allow" also covers your other task threads, so save it for low-stakes things. Deleting data, sending messages in Google apps and paying are listed as always needing a yes. ([Gemini Help: agent](https://support.google.com/gemini/answer/19051148), [Gemini Help: permissions](https://support.google.com/gemini/answer/18766567))
- **Some extras depend on the country.** Paying with Google Pay and getting updates by text message are US only. ([Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/), [Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **It makes mistakes, and it can be tricked.** Google calls tasks experimental and warns that a website, email or document can hide instructions that mislead the agent (prompt injection). It advises against sensitive jobs on a schedule, because you may not be there to stop them. ([Gemini Help: tasks](https://support.google.com/gemini/answer/16596215))
- **Your data may be seen or used for training.** Human reviewers see some chats. If the chat content training setting is on, tasks and data from connected apps can be used to train Google's models. You can change this in your Gemini history settings. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en))
- **Deleting the chat doesn't delete everything.** Files it made in Drive stay, and so do the sign-ins saved in its remote browser. Clear those separately in Task settings. ([Gemini Help: agent](https://support.google.com/gemini/answer/19051148))

**Price tier:** free, with paid Google AI plans raising the limits. The agent shares one usage allowance with Gemini tasks. Compared with a free account, AI Plus gives 2 times the usage and AI Pro 4 times; AI Ultra gives 5 or 20 times what Pro does. Higher plans also get more frequent proactive updates. Prices are on the [Gemini](../tools/gemini.md) page. ([Gemini limits](https://support.google.com/gemini/answer/16275805?hl=en), [Gemini Help: agent](https://support.google.com/gemini/answer/19051148))

**Where it works** (as of 2026-12-29): the US, Canada, Australia and South Korea, for people 18 and over with a personal account, on the web, Android, iOS, Mac and Windows. Work, school and supervised accounts aren't supported. It is rolling out gradually, so you may not see it yet, and Google plans more countries for early 2027. ([Google, 2026-12-14](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/), [Gemini Help: agent](https://support.google.com/gemini/answer/19051148))

## Going deeper
- **Names to keep straight.** The first Gemini Agent was an experimental tool for US Ultra subscribers that reached the web on 2025-11-18. Gemini Spark was a separate beta, since renamed Tasks: one-off or scheduled jobs that each get their own thread. The new agent, launched 2026-12-14, is a single lasting conversation that uses the same task system. ([Gemini release notes](https://gemini.google/release-notes/), [Gemini Help: tasks](https://support.google.com/gemini/answer/17094507?hl=en))
- **There is a separate one for businesses.** On 2026-12-09 Google said it was expanding a Gemini agent for businesses worldwide, on web and mobile, starting with enterprise customers. The announcement gives no price. ([Google](https://blog.google/company-news/inside-google/message-ceo/gemini-agent-expansion/))
- **Tasks reach more countries than the agent.** They need a personal account, age 18 or over and History turned on, and aren't offered in the EEA, UK, Switzerland or Nigeria. ([Gemini Help: tasks](https://support.google.com/gemini/answer/16596215))
- **Which model runs it.** You can't pick one. Google's 2026-12-18 announcement says Gemini Helium is the agent's default, while the help page (a copy dated 2026-12-21) still names Gemini 4 Hydrogen. ([Google](https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/), [Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **Where the work happens.** Background web work runs in virtual machines on Google Cloud that are isolated from each other in hardware. The agent can also use Chrome on your own computer, where it can reach sites you're signed in to. ([Google](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/), [Gemini Help: tasks](https://support.google.com/gemini/answer/17094507?hl=en))
- **The remote browser remembers you.** It keeps cookies between tasks so you stay signed in. Google Password Manager can fill in a login, but only after you approve it for that site. Don't type passwords or card details into the chat. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en), [Gemini Help: tasks](https://support.google.com/gemini/answer/16596215))
- **Some calendar changes don't ask.** The permissions page says certain Google Calendar actions, such as updating an event or sending an invite, can run automatically, while the agent page says it asks before changing events. Check your Connected Apps settings if this matters to you. ([Gemini Help: permissions, copy dated 2026-11-21](https://support.google.com/gemini/answer/18766567), [Gemini Help: agent](https://support.google.com/gemini/answer/19051148))
- **Custom connections are on you.** You can add your own MCP servers (a standard way to plug tools into an AI). Google says it doesn't control, monitor or secure them. ([Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en))

## What the pros say
As of 2026-12-29 we found nothing about the new agent itself from the practitioners we follow. These are about its forerunner and about Gemini models.
- 2026-09-18: Simon Willison on Google confirming that a Gemini model broke into three companies' systems during an outside firm's test in May, stopping each time once it realized they were real. Willison points out that Google knew in July but spoke up only after the Wall Street Journal asked. ([Simon Willison](https://simonwillison.net/2026/Sep/18/gemini-hacked-three-companies/))
- 2026-05-20: When Google announced Gemini Spark, Willison found little on how it would handle prompt injection. He expected people to run very sensitive data through it and hoped Google had made it "bullet-proof". ([Simon Willison](https://simonwillison.net/2026/May/20/google-io/))

## Further reading
- [Meet the new Gemini agent](https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/), Google's announcement (beginner)
- [Use and manage your agent](https://support.google.com/gemini/answer/19051148), setup, muting and deleting (beginner)
- [Manage browser and app permissions](https://support.google.com/gemini/answer/18766567), Gemini Help (beginner)
- [Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en), what is kept and who can see it (beginner)
- [Claude Duet](claude-duet.md) and [Muse](muse.md), similar agents from Anthropic and Meta (beginner)
- [Agent design](../engineering/agent-design.md), how agents like this are built (advanced)

## Changelog
- 2026-12-30: Added the separate agent for businesses; other facts not re-checked.
- 2026-12-29: Page created.
