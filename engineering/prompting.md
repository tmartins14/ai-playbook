# Prompting
Last checked: 2026-12-25 · Level: everyone → builders

## In plain English
A prompt is what you type to an AI. The AI can't read your mind, so it fills any gaps with a safe, generic guess. Good prompting means removing the guesswork: say what you want, who it's for, why, and what "good" looks like. Most bad answers come from short, vague requests, not from a bad AI.

## When you'd use it
- Asking for an email and getting something stiff and generic: say who it's to, the tone, and the one point it must make.
- Planning a trip: give dates, budget, who's going and what you hate, not just "plan a trip to Lisbon".
- At work: paste the document and say what decision the summary is for.

## Doing it well
1. **Be specific about the outcome.** Say the audience, length, depth and constraints. A vague ask gets a generic answer. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
2. **Explain why.** A reason behind a rule ("it's read aloud, so no lists") helps the model make good calls on things you didn't mention. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
3. **Show an example.** One good example teaches format and tone faster than a paragraph of description. Add more only if needed, and keep them consistent. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
4. **Say what you want, not only what to avoid.** "Write in short paragraphs" works better than "don't use bullet points". ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
5. **Let it think on hard problems.** Turn on extended thinking or reasoning where the app offers it, or ask it to work step by step. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
6. **Give it permission to say "I don't know".** That reduces made-up answers. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))
7. **Iterate.** Treat the first answer as a draft and say what to change. Split a big job into steps. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering))

## Going deeper
- **Structure long prompts.** Headings or XML-style tags separate instructions from pasted material. Anthropic's two guides differ here: its blog says tags are optional with current models and clear headings work as well, while its developer docs still recommend tags for prompts that mix instructions, context and examples. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering), [Claude docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))
- **Keep roles light.** Stating the perspective you want ("focus on risk") usually beats a heavy persona ("you are a world-class analyst"). For apps, the docs say even one sentence of role in the system prompt helps. ([Anthropic](https://claude.com/resources/articles/best-practices-for-prompt-engineering), [Claude docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))
- **Put long documents first.** For inputs over about 20,000 tokens, place the documents near the top and your question at the end, and ask for relevant quotes before the answer. ([Claude docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices))
- **Prompts are model-specific.** Each lab publishes guidance tuned to its current models; check the vendor's guide when you switch. ([Claude docs](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices), [OpenAI docs](https://developers.openai.com/api/docs/guides/prompt-engineering))
- **Prompting is now one part of context engineering**: everything the model sees, not only your instructions. See [Context](context.md). ([Anthropic Engineering](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents))

## What the pros say
- 2026-09-17: Matt Pocock popularised the "grill me" pattern, where you have the AI interview you relentlessly before it builds anything. ([Pragmatic Engineer](https://newsletter.pragmaticengineer.com/p/ai-skills-with-matt-pocock), [skills repo](https://github.com/mattpocock/skills))
- 2026-11-14: Lauren Tan argues that a correction you keep repeating in prompts should become an automatic check instead. ([TeamDay write-up of her AI Engineer talk](https://www.teamday.ai/ai/lauren-tan-spacexsi-grok-bot-11000-agent-prs-lint-rules))

## Further reading
- [Best practices for prompt engineering](https://claude.com/resources/articles/best-practices-for-prompt-engineering), Anthropic (beginner)
- [Prompt engineering overview](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview), Claude docs (advanced)
- [Prompt engineering guide](https://developers.openai.com/api/docs/guides/prompt-engineering), OpenAI docs (advanced)
- [Effective context engineering for AI agents](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents), Anthropic (advanced)

## Changelog
- 2026-12-25: Refreshed against sources. Corrected the XML tags and roles points, where Anthropic's blog and developer docs differ; added long-document ordering.
- 2026-12-21: Refreshed against sources; no changes needed.
- 2026-12-19: Refreshed against sources; no changes needed.
- 2026-12-16: Page created.
