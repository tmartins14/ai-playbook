# Models and effort
Last checked: 2027-01-01 · Level: everyone → builders

## In plain English
Most AI apps give you two dials. The first is which model answers: bigger models handle harder problems but are slower and cost more, smaller ones are quick and cheap. The second is effort, sometimes called thinking or reasoning: how long the model works on a problem before it replies. More effort helps on hard problems and just wastes time on easy ones. For everyday use, the app's defaults are usually right, and a clearer request beats turning either dial.

## When you'd use it
- A quick question or a short email: the default model, low or default effort.
- A tricky bug, a contract to check, a plan with many moving parts: a bigger model or more effort.
- Answers feel slow and over-explained on simple tasks: turn effort down.

## Doing it well
1. **Check the request before the dials.** If the AI got it wrong, first look at whether it had the right context and a clear ask. Anthropic's guidance for Claude Code puts this before changing model or effort. ([Claude](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code))
2. **Start from the default effort.** Treat effort as a standing preference for your kind of work, not something to change every message. ([Claude](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code))
3. **Move up a model when it tried and still failed.** If it had what it needed and was still wrong, switch to a larger model. If the work is routine, drop to a smaller one. ([Claude](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code))
4. **Raise effort when it cuts corners.** Skipped a file, didn't run the tests, didn't double-check: those are signs effort is too low. ([Claude](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code))
5. **Don't max everything.** The highest setting can make a model slow and overthink ordinary requests. ([Simon Willison, 2026-06-02](https://simonwillison.net/2026/Jun/2/opus-4-8-on-max/))

## Going deeper
**Effort is a dial on the API, not just in apps** (as of 2027-01-01):
- **Claude.** The `effort` setting (`output_config.effort`) takes `low`, `medium`, `high`, `xhigh` or `max`. The default is `high` on most models and `medium` on Opus 5.6, Sonnet 5.6, Opus 5.5 and Haiku 5.5. It covers all output: text, tool calls and thinking. It shapes how many tokens Claude spends but is not a hard budget; `max_tokens` is the hard cap. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort))
- **Effort changes tool use too.** Lower effort means fewer, combined tool calls and terser updates; higher effort means more calls and more explanation. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort))
- **Retest when you change models.** The same level doesn't mean the same amount of thinking from one model to the next; Anthropic says to test levels again when moving to Opus 5.6 or Sonnet 5.6. Both always think, so effort is the main control. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort))
- **Effort vs thinking.** On Claude, the `thinking` setting decides whether the model uses thinking blocks; effort decides how much work goes into the whole reply, including how often it thinks. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort))
- **OpenAI.** `reasoning.effort` ranges from `none` through `minimal`, `low`, `medium`, `high` and `xhigh` to `max`; which values work depends on the model. GPT-6.3 Astra takes `low` to `max` and uses `medium` if you don't set it. Reasoning tokens are hidden but billed as output and take up context. If `max_output_tokens` runs out, you can pay for reasoning and get no visible answer; OpenAI suggests reserving at least 25,000 tokens while you experiment. ([OpenAI docs: Reasoning](https://developers.openai.com/api/docs/guides/reasoning))
- **Prompt caching.** Changing Claude's top-level effort between requests in one conversation can invalidate the cache, so hold it steady per workload; where supported, per-message effort lets you vary it without losing the cache. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort))

**Picking a model for an app you build:**
- **Two starting points.** Start small (Haiku) and upgrade only where tests show gaps, or start big (Opus) and step down model or effort once it works. If Opus still falls short at `xhigh` or `max`, Anthropic suggests moving up to Fable. ([Claude docs: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))
- **Effort before model.** Anthropic notes that tuning effort is often a better lever than switching models. ([Claude docs: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))
- **Cost per task, not per token.** Larger models cost more per token but can finish hard jobs in fewer steps, so the total can come out lower. ([Claude](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code))
- **Mix models.** Pair a cheaper model doing most of the work with a frontier model it escalates to, so most tokens bill at the lower rate. ([Claude docs: Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model))
- **Test on your own data.** Both labs say effort's impact varies by task; compare settings on your own examples. See [Models](../models/README.md) for current models and prices. ([Claude docs: Effort](https://platform.claude.com/docs/en/build-with-claude/effort), [OpenAI docs: Reasoning](https://developers.openai.com/api/docs/guides/reasoning))

## What the pros say
- 2026-06-02: Simon Willison found Opus 4.8 in the Claude app slow and overthinking at Max effort; dropping back to the default of High fixed it. ([Simon Willison](https://simonwillison.net/2026/Jun/2/opus-4-8-on-max/))

## Further reading
- [Choosing a Claude model and effort level in Claude Code](https://www.claude.com/blog/claude-model-and-effort-level-in-claude-code), Anthropic, 2026-07-07 (beginner)
- [Models](../models/README.md), current models and prices in this playbook (beginner)
- [Choosing a model](https://platform.claude.com/docs/en/about-claude/models/choosing-a-model), Claude docs (advanced)
- [Effort](https://platform.claude.com/docs/en/build-with-claude/effort), Claude docs (advanced)
- [Reasoning models](https://developers.openai.com/api/docs/guides/reasoning), OpenAI docs (advanced)

## Changelog
- 2027-01-01: Re-checked against sources; added when Anthropic suggests moving from Opus to Fable.
- 2026-12-25: Refreshed against sources; added GPT-6.3 Astra's effort levels and default.
- 2026-12-21: Updated default effort levels for Opus 5.6 and Sonnet 5.6; added retesting advice.
- 2026-12-20: Refreshed against Claude and OpenAI docs: added per-message effort for caching and the full list of OpenAI effort values. Other facts unchanged.
- 2026-12-17: Page created.
