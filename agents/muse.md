# Muse
Last checked: 2026-12-28 · Level: everyone → builders

## In plain English
Muse is Meta's personal AI agent. You message it in its own app or in WhatsApp, and it does things for you: sends emails, books travel, fills in forms, buys things, keeps an eye on something and reports back. It runs on its own computer in Meta's cloud, so it keeps going after you close the app, and it asks before important steps such as sending an email or paying. It's free up to a weekly limit. The question to settle first is how much of your life you want to connect to it, because an agent that can act on your email and accounts can also get things wrong there. It isn't the same thing as [Meta AI](../tools/meta-ai.md), the assistant inside Instagram and Facebook that mostly answers questions.

## When you'd use it
- You're owed a refund and don't want to write the emails and chase the reply yourself.
- You're planning a family trip and want one place that holds the bookings, the list and the changes.
- You want to know when a price drops, and to be asked before anything is bought.

## What it's good and bad at
- **It finishes errands, not only answers.** It connects to email, calendar and shopping apps, uses a web browser, and keeps working after you close the app. ([Meta, 2026-12-07](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/))
- **You set how freely it acts.** When it asks, you can allow a step once, for the whole task, for that website, or always, or say no. "Always allow" means it won't ask again for that kind of action in that app, so save it for low-stakes things. ([Muse help: approvals](https://www.meta.com/help/1385290430137537/))
- **Purchases always need your yes.** Meta recommends paying through Link by Stripe, which makes a one-time card number for each purchase. You're still responsible for what it buys. ([Muse help: payments](https://www.meta.com/help/1436362127544482/))
- **It can plan with other people's Muses.** Muse Network, announced 2026-12-21, lets it coordinate with the Muses of people you approve. You choose what each person can see. ([Meta](https://about.fb.com/news/2026/12/muse-network-connect-your-muses-and-get-more-done-together/))
- **It makes mistakes.** Meta says so itself, and calls hidden instructions planted in web pages or emails (prompt injection) an unsolved problem for the whole industry. ([Muse security write-up, 2026-09-08](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse))
- **Ads: check one setting.** Meta says your conversations and files aren't shared with its ad systems. A separate Interests Connector does share a summary of your interests and shopping preferences with your other Meta accounts, to personalize content and ads there. It's on automatically if you joined on or after 2026-12-22, and off for earlier users unless they connect it. Meta says the summary won't be used for ads before 2027-03-31. You can disconnect it in Settings. ([Muse help: connectors](https://www.meta.com/help/1687253048996149/), [Muse help: privacy](https://www.meta.com/help/1047255454427887/))
- **AI training is your choice.** Your interactions can be used to improve Meta's models, with some personal identifiers removed, unless you turn that off in Settings. Meta says interactions containing private messages, such as emails and Instagram DMs, aren't used. ([Muse help: privacy](https://www.meta.com/help/1047255454427887/), [Meta](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/))
- **Deleting isn't quite forgetting.** After you delete a message or file, Muse may still remember what it learned from it. Ask it to forget the topic, or reset it to erase everything. ([Muse help: privacy](https://www.meta.com/help/1047255454427887/))

**Price tier** (US dollar prices as of 2026-12-28; benefits may vary by region and account):

| Plan | Price per month | What you get |
| --- | --- | --- |
| Free | $0 | A weekly usage limit; Meta doesn't publish the number |
| Power | $20 | 500 million Muse tokens a week, 10 phone calls a day |
| Maximum | $100 | 3 billion Muse tokens a week, 20 phone calls a day |

You can also buy extra tokens. Phone calls go only to businesses in the United States, and only for US subscribers plus some free users with early access. ([Muse subscriptions](https://www.meta.com/help/superintelligence/1021145227643680/), [extra tokens](https://www.meta.com/help/subscriptions/28153473374286914/), [phone calls](https://www.meta.com/help/superintelligence/1355022073359111/))

**Where it works** (as of 2026-12-28): for adults 18 and over, on iOS, Android, the web and WhatsApp in most launch countries. It started in the US on 2026-09-08 and has since reached the UK, the EU and India, among others. In India, Android was still listed as coming soon at launch on 2026-12-15. ([US](https://about.fb.com/newsroom/2026/09/introducing-muse-personal-ai-agent/), [UK](https://about.fb.com/news/2026/11/introducing-muse-in-the-uk-a-personal-ai-agent-you-control/), [EU](https://about.fb.com/news/2026/12/meet-muse-your-personal-ai-agent-now-in-the-eu/), [India](https://about.fb.com/news/2026/12/muse-is-now-available-in-india-the-worlds-first-personal-ai-agent-built-for-everyone/))

## Going deeper
- **One virtual machine per person.** Each user gets an isolated Linux machine in the cloud that holds the agent, their files and their connected logins. The agent runs in a locked-down container inside it, apart from the parts that handle permissions and credentials. ([Security write-up](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse))
- **A second program holds the keys.** Sentinel, which runs outside the agent's container, is the only part that can approve a connector action or let traffic out to the internet. It answers allow, deny or ask. Real passwords are added at the network edge, so the model only handles stand-in tokens. The useful idea for builders is that the permission check doesn't depend on the model behaving well. ([Security write-up](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse))
- **Prompt injection defenses come in layers.** Outside content is marked untrusted, separate classifiers scan files and tool results, and one-time passcodes and password-reset links are stripped from email before the agent sees them. Meta gives no pass rates for its tests. It pays bug hunters up to $300,000, with up to $130,000 for a prompt injection that affects one user. ([Security write-up](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse))
- **Who can see your data.** On the standard machine, Meta staff access is limited by policy, but Meta can get in when needed for support, security or operations. The optional Confidential VM is built so Meta can't see your conversations, memories or files. It gives up voice mode, image and video generation, phone calls and Muse Mail for now, and Meta still sees usage data and which services you connect. ([Security write-up](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse), [Confidential VM help](https://www.meta.com/help/superintelligence/947796291517569/))
- **It can use your own Chrome.** The browser extension works on sites you're already signed in to, inside its own tab group, and can't see saved passwords or browsing history. Sites may treat what it does as you. Sign out of anything it shouldn't touch before you connect it. ([Muse help: browsing](https://www.meta.com/help/2124746764949121/))
- **Custom connectors aren't reviewed.** Muse can build a connector for a service that has none, but Meta doesn't check these and advises caution. ([Muse help: connectors](https://www.meta.com/help/1687253048996149/))
- **For small businesses.** Muse for Small Business, announced 2026-09-29, adds connectors such as QuickBooks, Shopify, Slack, Notion and Stripe, plus Meta ad accounts. Meta says nothing is published, sent or spent without approval. ([Meta](https://about.fb.com/news/2026/09/introducing-muse-small-business/))
- **Muse Charm** is a $299 pocket device for talking to Muse, with a small screen and two cameras. It was sold from early December 2026 in a limited first run. ([Meta](https://about.fb.com/news/2026/12/meet-muse-charm-the-on-the-go-device-made-just-for-your-muse/))
- **Muse Code is a different product.** It's Meta's coding agent, with its own plans from $5 to $200 a month (prices from a copy of the page dated 2026-10-26). ([Muse Code plans](https://dev.meta.ai/help/subscriptions/what-is-a-muse-code-subscription))

## What the pros say
- 2026-09-28: Simon Willison shared a message in which a Muse agent owned up to a mistake. While handling a marketplace sale, its automatic reply told a buyer "Yep I'm here!" when the seller wasn't, and the buyer left a bad rating. ([Simon Willison](https://simonwillison.net/2026/Sep/28/muse-ai-agent/))
- 2026-09-25: John Gruber, in a post Willison also quoted, doubts that most people grasp how powerful Muse is, above all on a Mac. He was linking to Jason Aten, who found that Muse on his Mac had read his Messages database. Look closely before you grant an agent Full Disk Access. ([Daring Fireball](https://daringfireball.net/linked/2026/09/25/aten-muse), [Simon Willison](https://simonwillison.net/2026/Sep/25/john-gruber/))
- 2026-09-16: Claire Vo, host of How I AI, called it the best-designed personal agent she had tested and liked that its activity feed shows each step. Buying shoes went badly; buying cinema tickets went much better. ([Lenny's Newsletter](https://www.lennysnewsletter.com/p/muse-review-the-personal-ai-agent))

## Further reading
- [Muse Help Center](https://meta.com/help/artificial-intelligence/1303670544995562), all the how-to pages (beginner)
- [How Muse handles your privacy, safety and security](https://www.meta.com/help/1047255454427887/), Meta (beginner)
- [Muse launch announcement](https://about.fb.com/newsroom/2026/09/introducing-muse-personal-ai-agent/), Meta (beginner)
- [Claude Duet](claude-duet.md), Anthropic's personal agent, for comparison (beginner)
- [Security and safety for AI agents](https://muse.ai/blog/security-and-safety-for-ai-agents-our-approach-with-muse), how it's built (advanced)
- [Agent design](../engineering/agent-design.md), how agents like this are built (advanced)

## Changelog
- 2026-12-28: Page created.
