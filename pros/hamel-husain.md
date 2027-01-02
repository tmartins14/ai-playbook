# Hamel Husain
Last checked: 2027-01-01

## Who
Machine learning engineer best known for teaching teams how to test AI products, a practice called evals. Works on Applied Evals at OpenAI, and was previously at Airbnb and GitHub. Co-teaches a paid course, AI Evals for Engineers and PMs, with Shreya Shankar. ([hamel.dev](https://hamel.dev/))

Worth knowing when you read the blog: many posts advertise the course, and some compare products from OpenAI, Husain's employer, with rivals. The October 2026 comparison below doesn't mention the job on the page itself. ([hamel.dev](https://hamel.dev/), [the comparison](https://hamel.dev/blog/posts/decision-model-evals/index.html))

## What Husain pushes
- **Look at your data first.** Read real conversations, write down what went wrong and group the failures, before you build any automatic test. Husain and Shankar call this error analysis and rank it above every other evals activity. ([Evals FAQ, updated 2026-11-28](https://hamel.dev/blog/posts/evals-faq/index.html))
- **Pass or fail, with a written reason.** A 1-to-5 score lets people hide in the middle. A yes or no with a short critique forces a decision and shows what to fix. ([Husain, updated 2026-09-01](https://hamel.dev/blog/posts/llm-judge/index.html))
- **One person decides what good means.** For most small and mid-sized companies, pick a single expert in the subject to set the standard. Bigger organizations may need several. ([Evals FAQ](https://hamel.dev/blog/posts/evals-faq/index.html))
- **Check the AI judge too.** If one model grades another, compare its grades with a person's, and report how often it catches real failures and how often it passes good answers. Plain agreement can look high when failures are rare. ([Husain, updated 2026-09-01](https://hamel.dev/blog/posts/llm-judge/index.html))
- **See the actual prompt.** Many frameworks rewrite your prompt or make extra calls behind the scenes. Look at what is really sent to the model before you adopt one. ([Husain, 2024-02-14](https://hamel.dev/blog/posts/prompt/index.html))

## Latest
- 2026-12-17: With Antaripa Saha, warns against choosing a model on somebody else's benchmark score. Use benchmarks to make a shortlist, read a handful of the transcripts to see if the grading is fair, then test on your own work. ([Husain and Saha](https://hamel.dev/blog/posts/benchmarks/index.html))
- 2026-10-20: With Saha, tested decision models, which return a probability instead of text, as judges on about 100 apartment-leasing conversations. OpenAI's scored highest but cost about 4.5 times as much as the cheapest one that met their bar. Their advice is to set your own cut-off instead of trusting the default of 0.50. It is one small dataset, and they say results vary a lot by task. ([Husain and Saha](https://hamel.dev/blog/posts/decision-model-evals/index.html))
- 2026-09-30: Reviewed Anthropic's eval-building commands for Claude Code. Liked how well they found problems unprompted, but disliked being pushed to choose a test before looking at any data, and would hold off using them for now. Anthropic's author planned changes, so this may be out of date. ([Husain](https://hamel.dev/blog/posts/claude-auto-evals/index.html))
- 2026-08-12: Notes from 13 sessions on AI product engineering. The suggested order is evals first, then search and context, then the system around the model, and further training only when the rest is used up. ([Husain](https://hamel.dev/notes/llm/ai-product-engineering/index.html))
- 2026-06-29: Argues that "hard to eval" is a sign of a design problem: if the builders can't check an answer, users can't either. Show sources and assumptions, and offer small changes people can accept or reject. ([Husain](https://hamel.dev/blog/posts/eval-smell/index.html))
- 2026-03-26: Says data science skills still matter when you build on someone else's model, and names five common mistakes: off-the-shelf metrics, unchecked AI judges, poor experiments, bad data and labels, and too much automation. ([Husain](https://hamel.dev/blog/posts/revenge/index.html))
- 2026-03-02 (updated 2026-08-31): Released free evals skills for coding agents with Shankar, including one that audits the tests you already have. They describe the skills as a starting point to adapt. ([Husain](https://hamel.dev/blog/posts/evals-skills/index.html), [evals-skills](https://github.com/ai-evals-course/evals-skills))
- 2026-01-18: Stopped using nbdev, a notebook-based coding tool Husain helped build, because AI coding tools work best with conventional code and popular languages. ([Husain](https://hamel.dev/blog/posts/ai-stack/index.html))

## Where to start
- [Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/index.html), 2024-03-29, the case for testing, told through one real product
- [A Field Guide to Rapidly Improving AI Products](https://hamel.dev/blog/posts/field-guide/index.html), 2025-03-24, what successful teams do, in six steps
- [AI Evals: Everything You Need to Know](https://hamel.dev/blog/posts/evals-faq/index.html), the long reference, updated 2026-11-28
- [Using LLM-as-a-Judge](https://hamel.dev/blog/posts/llm-judge/index.html), how to build an AI grader you can trust
- [Evals](../engineering/evals.md) in this playbook, for the short version

## Changelog
- 2027-01-01: Page created.
