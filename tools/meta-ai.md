# Meta AI
Last checked: 2026-12-29 · Level: everyone → builders

## In plain English
Meta AI is the assistant built into WhatsApp, Instagram, Facebook, Messenger and Meta's smart glasses. It also has its own app and website, meta.ai. You can ask it questions, talk to it out loud, show it a photo, or have it make images. Its main advantage is that it sits inside apps you may already use, so there's nothing new to install, and everyday use is free. The trade-off is privacy: in most regions, what you tell it can shape the ads and posts Meta shows you. It isn't the same thing as Muse, Meta's separate agent that does tasks for you.

## When you'd use it
- You're in a WhatsApp group planning a dinner and want a quick suggestion without leaving the chat.
- You want to compare products, or look through Facebook Marketplace, by describing what you need.
- You wear Meta glasses and want to ask about what you're looking at.

## What it's good and bad at
- **It's where you already are.** Meta AI works in search bars, group chats and posts across Meta's apps, and in its own app and on the web. ([Meta, 2026-04-08](https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/))
- **Seeing and talking.** It can read photos, answer questions about what your phone camera sees, and hold a voice conversation you can interrupt. ([Meta, updated 2026-05-12](https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/))
- **Shopping and local tips.** It searches Marketplace and other sites, and draws on public posts from Meta's apps. Posts are opinions, so check anything that matters. ([Meta](https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/))
- **Some tasks, in some places.** Since 2026-07-24 it can connect to email and calendar, write a daily briefing, research a topic and make slides. Meta said this was starting in "select markets" in the Meta AI app and on meta.ai, didn't name them, and promised more countries and WhatsApp later. ([Meta](https://about.fb.com/news/2026/07/meta-ai-muse-spark-doesnt-just-think-it-acts/))
- **It can be wrong.** WhatsApp's help page warns that some AI messages may be inaccurate or inappropriate. ([WhatsApp Help](https://faq.whatsapp.com/2257017191175152))
- **Your chats can shape your ads.** Since 2025-12-16, in most regions, what you say to Meta AI is a signal for the ads and posts you see. Meta says it doesn't use chats about religion, politics, health, sexual orientation, ethnic origin, philosophical beliefs or union membership to show ads. ([Meta](https://about.fb.com/news/2025/10/improving-your-recommendations-apps-ai-meta/))
- **Chats with it aren't like chats with friends.** Personal WhatsApp messages stay end-to-end encrypted, but Meta receives what you send to Meta AI and uses it to improve its AI. In a group it reads only messages that mention @Meta AI. ([WhatsApp Help](https://faq.whatsapp.com/2257017191175152))
- **There is a private mode.** Incognito Chat, announced 2026-05-13 for WhatsApp and the Meta AI app, doesn't save the conversation, and Meta says even it can't read it. It was due to roll out over several months, so you may not have it. ([Meta](https://about.fb.com/news/2026/05/incognito-chat-whatsapp-meta-ai/))

**Price tier** (Meta One, US dollar prices as announced 2026-09-15; they vary by region and app):

| Plan | Price per month | What you get for AI |
| --- | --- | --- |
| Free | $0 | Everyday Meta AI use |
| Core | $7.99 | More image and video generation, more voice effects |
| Premium | $19.99 | Everything in Core, with the most room for AI creation |

Cheaper single-app plans and pricier creator and business plans also exist. ([Meta One](https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/))

## Going deeper
- **Names to keep straight.** Meta AI is the assistant. Muse is a separate personal agent that fills in forms, sends invites and connects to other apps. Muse Spark, Wonder and Ember are models, and Muse Code is a coding agent. See [Muse](../agents/muse.md) and [Agent tools](../agents/README.md). ([Meta's 2026 highlights](https://about.fb.com/news/2026/12/meta-2026-highlights-ai-glasses-data-centers-muse-youth-well-being/), [Muse Ember](https://research.meta.ai/blog/muse-ember-1-1), [Muse Code](https://dev.meta.ai/products/muse-code))
- **Which model you get.** Meta AI runs on Muse Spark plus specialized models. It has an Instant mode and a slower Thinking mode, and you can switch between them. ([Highlights, 2026-12-18](https://about.fb.com/news/2026/12/meta-2026-highlights-ai-glasses-data-centers-muse-youth-well-being/), [Meta](https://about.fb.com/news/2026/04/introducing-muse-spark-meta-superintelligence-labs/))
- **WhatsApp and the rest of Meta.** Meta AI chats on WhatsApp are used across Meta's other apps only if you've added that WhatsApp account to Accounts Center. ([Meta](https://about.fb.com/news/2025/10/improving-your-recommendations-apps-ai-meta/))
- **Deleting what it knows.** Typing `/reset-ai` in a chat deletes your AI messages in Messenger, Instagram or WhatsApp. ([Meta](https://about.fb.com/news/2023/09/privacy-matters-metas-generative-ai-features/))
- **How the private mode works.** Incognito Chat uses Private Processing, which handles messages in a secure environment Meta says it can't access. That is Meta's own description. ([Meta](https://about.fb.com/news/2026/05/incognito-chat-whatsapp-meta-ai/))
- **Marked images.** Images and videos made in Meta AI or Muse carry Content Seal, an invisible watermark that helps label them as AI-made when shared on Meta's apps. ([Meta, 2026-12-16](https://about.fb.com/news/2026/12/introducing-muse-image-2-muse-video-2-new-ai-features/))
- **For developers.** The Muse models are sold through the Meta Model API: as of 2026-12-23, Muse Spark 1.3 costs $1.25 / $4.25 per million input / output tokens. See [Models](../models/README.md). ([Meta Model API pricing](https://dev.meta.ai/docs/pricing-rate-limits))

## What the pros say
- 2026-06-01: Simon Willison on hackers who got Meta's AI support bot to hand over well-known Instagram accounts, in one case simply by asking it to link a new email address. The lesson drawn: never wire a support bot so that one request can take over an account. ([Simon Willison](https://simonwillison.net/2026/Jun/1/hackers-simply-asked-meta-ai/))
- 2026-04-08: Willison called the tools inside meta.ai's chat "quite strong", including running Python and finding objects in a picture, and liked that Meta didn't hide the list of them. ([Simon Willison](https://simonwillison.net/2026/Apr/8/muse-spark/))

## Further reading
- [About Meta AI on WhatsApp](https://faq.whatsapp.com/2257017191175152), what it can and can't read (beginner)
- [How Meta AI chats affect your feed and ads](https://about.fb.com/news/2025/10/improving-your-recommendations-apps-ai-meta/), Meta (beginner)
- [Incognito Chat with Meta AI](https://about.fb.com/news/2026/05/incognito-chat-whatsapp-meta-ai/), Meta (beginner)
- [Meta One plans](https://about.fb.com/news/2026/09/introducing-meta-one-subscription-service-more-features-ai/), what's free and what's paid (beginner)
- [Meta AI Research](https://research.meta.ai/), model announcements (advanced)
- [Meta Model API models](https://dev.meta.ai/docs/models.md), the full list for developers (advanced)

## Changelog
- 2026-12-29: Rechecked against sources. Added where the July task features started and fixed the sources for Muse Ember and Muse Code. The developer price page came back as an October copy, so that price keeps its 2026-12-23 date.
- 2026-12-23: Page created.
