# Agent design
Last checked: 2026-12-30 · Level: everyone → builders

## In plain English
A chatbot answers. An agent acts: it is an AI model given tools (search, files, email, a browser, code) and left to decide which to use, step by step, until a task is done. Designing one means choosing how much freedom to give it, which tools it gets, how it checks its own work, and where a person has to say yes before it goes further. Most of the craft is restraint: the simplest setup that does the job is usually the most reliable one. If a fixed recipe of steps works, you don't need an agent at all.

## When you'd use it
- A job whose steps you can't list in advance, such as fixing a bug across a codebase or researching a question that leads to more questions.
- Work that needs judgment on messy input, such as sorting support tickets or reviewing documents, where hand-written rules keep breaking.
- You've been copying text between an AI chat and other apps all day, and want the AI to use those apps itself.

## Doing it well
1. **Start with the simplest thing that works.** Try one well-prompted model call first, then a fixed workflow, and only then a free-running agent. Anthropic's advice: "we recommend finding the simplest solution possible, and only increasing complexity when needed." ([Anthropic Engineering, 2024-12-19](https://www.anthropic.com/engineering/building-effective-agents))
2. **Use an agent only where the steps can't be predicted.** If a deterministic script or rule would do, OpenAI's guide says to use that instead; agents fit judgment calls, rules that are hard to maintain and unstructured data. ([OpenAI guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
3. **Get one agent working before adding more.** OpenAI recommends pushing a single agent as far as it goes, and splitting into several only when instructions or tools get too tangled for one. ([OpenAI guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
4. **Give it few, well-described tools.** Build tools for the jobs that matter rather than wrapping every API endpoint, describe each one as you would to a new hire, and use clear parameter names. ([Anthropic Engineering, 2025-09-11](https://www.anthropic.com/engineering/writing-tools-for-agents))
5. **Let it check its own work.** Agents do better in a loop of gather context, act, verify, repeat. Verification can be rules (a linter or tests), a screenshot to look at, or another model judging against criteria, though the article warns that last one is usually not very robust. ([Claude, 2025-09-29](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk))
6. **Make a person approve the risky steps.** Hand control back when the agent keeps failing or before anything sensitive or irreversible, such as payments, large refunds or cancellations. ([OpenAI guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))
7. **Test in a sandbox first.** Autonomy costs more and errors compound over many steps, so test heavily somewhere safe before real use. ([Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents))

## Going deeper
**Workflows vs agents.** Anthropic separates workflows, where your code sets the path and the model fills in steps, from agents, where the model directs its own process and tool use. Five workflow patterns cover most needs ([Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents)):
- **Prompt chaining:** a fixed sequence of calls, with checks in code between steps. Trades speed for accuracy.
- **Routing:** classify the input, then send it to a specialized prompt or a cheaper model.
- **Parallelization:** split independent subtasks, or run the same task several times and vote.
- **Orchestrator-workers:** one model breaks a task down on the fly and hands pieces to workers, as in edits spread across many files.
- **Evaluator-optimizer:** one model drafts, another critiques, in a loop, when there are clear criteria to judge against.

**Multi-agent shapes.** OpenAI's guide names two: a manager that calls specialist agents as tools and keeps the conversation, and a decentralized setup where agents hand control to each other. ([OpenAI guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))

**Tool design** ([Anthropic Engineering, 2025-09-11](https://www.anthropic.com/engineering/writing-tools-for-agents)):
- Combine multi-step chores into one tool (one `schedule_event` instead of separate list and create calls).
- Name related tools by service, such as `asana_search`, so the agent picks the right one. Whether the service name works better at the start or the end varies by model, so test it.
- Return names and plain text rather than opaque IDs, and offer a concise or detailed response mode. In Anthropic's example the concise reply used about a third of the tokens.
- Paginate, filter or truncate large results with sensible defaults; Claude Code caps a tool response at 25,000 tokens by default (as of 2025-09-11).
- Write error messages that tell the agent what to do next.
- Design tools so mistakes are hard to make: requiring absolute file paths removed a class of errors in Anthropic's coding-agent work. ([Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents))

**Guardrails.** Layer several: relevance and safety classifiers (including for prompt injection), filters for personal data, moderation, a risk rating per tool (low, medium, high) that decides when to ask a person, rules-based checks, and validation of the final output. ([OpenAI guide](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/))

**Frameworks.** Agent SDKs help you start fast but can hide the actual prompts and responses, which makes debugging harder. Anthropic suggests starting with the model API directly and reading a framework's code before relying on it. ([Anthropic Engineering](https://www.anthropic.com/engineering/building-effective-agents))

**A worked example.** xAI says two engineers built its Grok Android app with agents merging 6,806 pull requests in a month. Coordinator agents handed out the work; separate workers wrote, reviewed and tested it. Every change had to pass automated tests, a review by an agent that wrote none of it, and a run on a device, and only changes of up to 150 lines of production code could merge without going to the top coordinator. These are the company's own figures. ([Grok, 2026-12-22](https://grok.com/news/how-we-built-grok-android))

**Context.** Long-running agents run out of room; sub-agents with clean context windows, compaction and notes kept outside the conversation are covered in [Context](context.md). ([Claude](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk))

## What the pros say
- 2026-12-25: Lauren Tan argues that the programming language you pick acts as a harness for agents: rules built into types, linters and compilers are enforced on every build, while written instructions fade as the context fills up. ([Turing Post](https://www.turingpost.com/podcast/s/turing_post/lauren_tan_poteto_your_programming_language_is_an_agent_harness))
- 2026-12-23: Vaibhav Srivastav of OpenAI says to settle what a good result is, and how it's measured, before starting an agent on an hours-long run, and to keep its guardrails in the project's `AGENTS.md`. ([Latent Space](https://latent.space/p/openai-agentic-modes/))
- 2026-12-18: Garry Tan's gstack adds a principle that a failed evaluation is an engineering lead to diagnose, not a reason to weaken the check, rerun until it passes or ship unverified. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-10-03: Simon Willison wants paid services to stop at a spending limit by default, since an agent can easily start one and a warning email won't stop the bill. ([Simon Willison](https://simonwillison.net/2026/Oct/3/default-hard-budget-caps/))
- 2026-09-17: Matt Pocock compares coding agents to the amnesiac lead in *Memento*: each session starts fresh, so the codebase and its docs have to carry what the agent needs to know. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock))
- 2025-06-16: Simon Willison's "lethal trifecta": never give one agent private data, content a stranger could have written, and a way to send information out. Hidden instructions in that content can then leak your data, and filters can't be relied on to stop it. ([Simon Willison](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/))

## Further reading
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents), Anthropic Engineering: workflows vs agents and the five patterns (beginner)
- [A practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/), OpenAI: components, orchestration, guardrails (beginner)
- [Writing effective tools for AI agents](https://www.anthropic.com/engineering/writing-tools-for-agents), Anthropic Engineering (advanced)
- [Building agents with the Claude Agent SDK](https://claude.com/resources/articles/building-agents-with-the-claude-agent-sdk), Claude: the gather, act, verify loop (advanced)
- [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic Engineering (advanced)
- [Evals](evals.md), how to test an agent before you trust it (beginner)
- [Claude Code](../agents/claude-code.md), a working coding agent to learn from (beginner)

## Changelog
- 2026-12-31: Added Simon Willison on the lethal trifecta and on spending limits.
- 2026-12-30: Refreshed against sources; corrected how xAI's coordinator agents worked, added a caution about using a model as judge, and added Lauren Tan's point on languages.
- 2026-12-24: Refreshed against sources; corrected the tool-naming advice and the refund example; added xAI's Android example and advice on long runs.
- 2026-12-21: Page created.
