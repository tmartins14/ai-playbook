# Evals
Last checked: 2026-12-27 · Level: everyone → builders

## In plain English
An eval is a test for AI output. You collect real examples of what you want the AI to handle, decide what a good answer looks like for each, and check the AI's answers against that, ideally automatically. Without evals, every change to a prompt or model is a guess judged by how a few answers "feel". With them, you can tell whether a change made things better or quietly broke something that used to work. Anyone can start one with a spreadsheet of 20 examples and a pass or fail column.

## When you'd use it
- You rely on the same prompt every week and want to know if a new model still does the job.
- You're building a chatbot or agent and need to know it works before customers see it.
- Something went wrong once and you want to make sure it never comes back.

## Doing it well
1. **Write down what "good" means first.** Make it specific and measurable: not "summarizes well" but a target you can check, across every dimension that matters, such as accuracy, tone, speed and cost. ([Claude docs: Define success criteria](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests))
2. **Start small, from real failures.** Anthropic's engineers say "20-50 simple tasks drawn from real failures is a great start"; you don't need hundreds of cases on day one. ([Anthropic Engineering, 2026-01-09](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
3. **Read the outputs yourself before automating.** Hamel Husain and Shreya Shankar recommend starting with error analysis: read 20 to 50 outputs, note what goes wrong, and group the failures into types. Repeat after every significant change. ([Hamel Husain, updated 2026-11-28](https://hamel.dev/blog/posts/evals-faq/))
4. **Use pass or fail, not 1-to-5 scores.** Binary judgments are easier to agree on; rating scales drift towards the middle. ([Hamel Husain, updated 2026-11-28](https://hamel.dev/blog/posts/evals-faq/))
5. **Use examples that look like real use.** Include messy cases: typos, two requests in one, very long inputs, ambiguous questions. A test set that doesn't match real traffic gives false comfort. ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices))
6. **Run them on every change.** Re-run evals when you change a prompt, a model or a tool, and keep adding new failures you find in real use. ([OpenAI docs: Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices))

## Going deeper
**Three ways to grade** (as of 2026-12-18):
- **Code.** Exact match, string checks, unit tests, static analysis. Fast, cheap and repeatable, but brittle and no good for open-ended answers. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **A model as judge.** Another model grades with a rubric or compares two answers. Flexible, but not deterministic, and it must be checked against human labels before you trust it. OpenAI advises pairwise or pass/fail judgments, asking the judge to reason before scoring, and watching for bias towards the first or the longer answer. ([OpenAI docs](https://developers.openai.com/api/docs/guides/evaluation-best-practices), [Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **People.** The most reliable and the slowest; mainly used to calibrate the automated graders. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))

**Making a model judge trustworthy:**
- Anthropic's docs suggest grading with a different model from the one that produced the answer, and constraining the grader's output (for example, "yes" or "no" only) so it's easy to parse. ([Claude docs](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests))
- Husain and Shankar suggest one judge per failure type, validated on 100 to 200 labelled examples per failure, tracking how often it catches real failures and how often it correctly passes good answers. ([Hamel Husain](https://hamel.dev/blog/posts/evals-faq/))
- Generic text-similarity metrics such as ROUGE and BERTScore rarely tell you whether an LLM app is working, though they can help when testing search. ([Hamel Husain](https://hamel.dev/blog/posts/evals-faq/))

**OpenAI's own eval tool is gone.** The Evals API and dashboard shut down on 2026-11-30; OpenAI lists Promptfoo as a replacement. ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations))

**Evals for agents:**
- **Vocabulary.** A task is one test; each attempt is a trial; the transcript is the full record; the outcome is the final state, such as whether a booking now exists. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **pass@k vs pass^k.** pass@k is the chance at least one of k tries works, fine when one good result is enough. pass^k is the chance all k work, which matters for customer-facing agents: a 75% success rate per try gives about 42% for three in a row. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **Capability vs regression.** Capability evals start with a low pass rate and show room to improve; regression evals should pass almost always and catch backsliding. Saturated capability evals can move into the regression set. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **Grade the outcome, not the path,** start each trial from a clean environment, and if a task fails every time, check the task before blaming the agent. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))
- **Test each step where things vary.** Single calls need instruction-following checks; agents need tool choice and argument checks; multi-agent systems add hand-off checks. OpenAI advises adding more agents only when evals justify it. ([OpenAI docs](https://developers.openai.com/api/docs/guides/evaluation-best-practices))

## What the pros say
- 2026-12-17: Hamel Husain and Antaripa Saha warn against choosing a model on a public benchmark score, because tasks and answer keys are often faulty. Use benchmarks to make a shortlist, read some of the transcripts, then test on your own work. ([Hamel Husain](https://hamel.dev/blog/posts/benchmarks/index.html))
- 2026-12-18: Garry Tan's gstack now tells its agents to treat a failed evaluation as a lead: keep the original failure record, find the root cause, and never weaken the check to get a pass. ([gstack CHANGELOG](https://github.com/garrytan/gstack/blob/main/CHANGELOG.md))
- 2026-11-28 (updated): Hamel Husain and Shreya Shankar's evals FAQ says that in their projects, 60 to 80% of development time goes to error analysis and evaluation, and that one domain expert should own the judgment of what's good. ([Hamel Husain](https://hamel.dev/blog/posts/evals-faq/))
- 2026-10-20: Hamel Husain and Antaripa Saha tested decision models, which return a probability instead of text, as judges. They advise tuning the pass mark on your own labelled examples instead of using the default of 0.50. Husain works at OpenAI, whose model scored highest in this one small test. ([Husain and Saha](https://hamel.dev/blog/posts/decision-model-evals/index.html), [hamel.dev](https://hamel.dev/))
- 2026-06-29: Husain argues that a product that is hard to test is hard for users to check as well, so design answers people can verify, with sources and assumptions shown. ([Hamel Husain](https://hamel.dev/blog/posts/eval-smell/index.html))
- 2026-01-09: Anthropic's engineers say eval scores can't be trusted until someone reads the transcripts behind them. ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents))

## Further reading
- [Define success criteria and build evaluations](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests), Claude docs (beginner)
- [Evaluation best practices](https://developers.openai.com/api/docs/guides/evaluation-best-practices), OpenAI docs (beginner)
- [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/), Hamel Husain and Shreya Shankar (advanced)
- [Hamel Husain](../pros/hamel-husain.md), dated highlights in this playbook (beginner)
- [Demystifying evals for AI agents](https://anthropic.com/engineering/demystifying-evals-for-ai-agents), Anthropic Engineering (advanced)
- [Models and effort](models-and-effort.md), test settings on your own data (beginner)

## Changelog
- 2027-01-01: Added two of Hamel Husain's posts and linked the new page. Other facts not re-checked.
- 2026-12-27: Re-checked against sources; no changes needed.
- 2026-12-22: Re-checked against sources. Added the benchmarks post and OpenAI's Evals shutdown; dropped an OpenAI citation that didn't support the text-similarity point.
- 2026-12-19: Added Garry Tan's gstack principle on failed evals.
- 2026-12-18: Page created.
