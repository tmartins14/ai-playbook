# Simon Willison
Last checked: 2027-01-01

## Who
Independent open source developer who has blogged since 2002 and now writes mostly about language models, coding agents and AI security. Co-created the Django web framework; builds Datasette, for exploring and publishing data, and LLM, a command-line tool for working with AI models. Named two risks that come up across this playbook: "prompt injection" and the "lethal trifecta". ([About page](https://simonwillison.net/about/))

Worth knowing when you read the blog: it carries a weekly sponsor. Willison says AI companies don't pay for coverage, but do often provide early access, free API credits and event invitations, and that OpenAI once paid for time spent at a GPT-5 preview. ([About page](https://simonwillison.net/about/))

## What Willison pushes
- **Text an AI reads can hijack it.** Apps mix your instructions with text from elsewhere, and a model can't reliably tell them apart. Willison proposed the name "prompt injection" for attacks that use this, in September 2022. ([Simon Willison, 2022-09-12](https://simonwillison.net/2022/Sep/12/prompt-injection/))
- **Avoid the lethal trifecta.** An agent is dangerous when it can see your private data, reads content a stranger could have written, and can send information out. Someone can hide an instruction in an email or web page and have your data sent to them. Willison's advice is never to combine all three, because filters can't be trusted to catch every attack. ([Simon Willison, 2025-06-16](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))
- **Have the agent write the test first.** Ask it to write tests, watch them fail, then write code until they pass. A test that never failed may not be checking the new code at all. ([Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/))
- **Don't hand people code you haven't checked.** Opening a pull request with unreviewed agent code passes the real work to the reviewer. Keep it small, test it yourself and show that it works. ([Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/anti-patterns/))
- **Keep a collection of things that work.** Save small working examples, then ask an agent to combine them into something new. ([Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/hoard-things-you-know-how-to-do/))

## Latest
- 2026-12-31: Tried Grok 5 before release and noted that Artificial Analysis puts it level with Gemini 4 Neon, just behind the best from OpenAI and Anthropic. Also covered River-1-Base, a very large open model from a new company, and praised both makers for sharing their training compute figures. ([Simon Willison](https://simonwillison.net/2026/Dec/31/grok-5-river-1/))
- 2026-12-30: Used Skydive, OpenAI's tool for controlling a Mac, to describe a simple 3D object out loud, have it modelled in Bambu Studio and send it to a 3D printer. ([Simon Willison](https://simonwillison.net/2026/Dec/30/jarvis/))
- 2026-12-30: Called Google's notice about a break-in at a Gemini testing environment "frustratingly vague", and quoted Helen Toner asking Google to say plainly whether model weights were stolen. ([Simon Willison](https://simonwillison.net/2026/Dec/30/helen-toner/))
- 2026-12-29: Had GPT-6.3 Astra and Claude Opus 5.6 edit some of the videos in a 25-day series, working from the footage and its subtitles, and judged the result about as good as editing by hand, or slightly better. Agents also made web pages from the transcripts, which keeps the words the speaker's own. ([Simon Willison](https://simonwillison.net/2026/Dec/29/advent-calendar-retrospective/))
- 2026-12-27: Says relying on coding agents has sharply lowered Willison's tolerance for technical debt, because an agent can do a cleanup in minutes and leave it ready to review. ([Simon Willison](https://simonwillison.net/2026/Dec/27/hn-51072289/))
- 2026-12-21: First look at the Claude 5.6 models: "major upgrades" at the same prices. Believes Sonnet 5.6 is now the strongest model people can use for free, though without much time spent on it yet. ([Simon Willison](https://simonwillison.net/2026/Dec/21/claude-5-6/))
- 2026-11-28: For posters, diagrams and 3D scenes, prefers a text model that writes code over an image model, because you can edit the result piece by piece. Image models still have a place for photorealism. ([Simon Willison](https://simonwillison.net/2026/Nov/28/code-driven-ai-illustrations/))
- 2026-11-24: Counts three turning points in twelve months: coding agents became reliable (November 2025), models could work through a hard problem given a goal and tools (June and July 2026), and models got good at 3D modelling and games (September and October 2026). ([Simon Willison](https://simonwillison.net/2026/Nov/24/llm-inflection-points/))
- 2026-11-09: Suggests opening a pull request with a short paragraph you wrote or chose yourself, and folding the agent's long description into a collapsed section below it. ([Simon Willison](https://simonwillison.net/2026/Nov/9/details-summary/))
- 2026-10-03: Argues that pay-by-usage services should cut you off at a spending limit by default, since agents make it easy to start paid services and a warning email won't stop the bill. ([Simon Willison](https://simonwillison.net/2026/Oct/3/default-hard-budget-caps/))
- 2026-07-31: Plans to use MCP, the standard for connecting AI to tools, more often now that its new version is simpler to build. Finds its tools easier to audit and control than an agent with open access to a command line. ([Simon Willison](https://simonwillison.net/2026/Jul/31/stateless-mcp/))

## Where to start
- [Agentic Engineering Patterns](https://simonwillison.net/guides/agentic-engineering-patterns/), a free guide to working with coding agents, one short chapter at a time
- [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), worth reading before you connect an agent to your email
- [2026 in LLMs (so far)](https://simonwillison.net/2026/Sep/27/2026-in-llms-so-far/), a recap of the year up to September
- [The weblog](https://simonwillison.net/), updated most days

## Changelog
- 2027-01-01: Added the Grok 5 and River-1-Base post.
- 2026-12-31: Page created.
