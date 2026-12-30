# Fine-tuning
Last checked: 2026-12-29 · Level: everyone → builders

## In plain English
Fine-tuning means training an existing AI model a bit more on your own examples, so it picks up a style, format or narrow skill without being told every time. It's like giving a new hire a stack of finished work to copy rather than a long instruction sheet. It's good at teaching how to answer (tone, structure, house rules) and poor at teaching new facts, which is what [RAG](rag.md) is for. Most people never need it: better prompts and a few examples in the prompt solve most problems. It has also become harder to get, as of December 2026: OpenAI shut down its self-serve fine-tuning on 2026-12-15, and the Gemini API has no model you can tune.

## When you'd use it
- A support bot that must always answer in one exact format and tone, and long instructions still don't hold it there.
- Turning a big, slow model's good answers into training data for a small, cheap model that does one job (called distillation).
- A narrow, repetitive task, such as labeling tickets into your own categories, run millions of times where every token of prompt costs money.

## Doing it well
1. **Build your tests first.** You can't tell whether tuning helped without an evaluation set of real examples and a clear definition of a good answer. Hamel Husain calls fine-tuning without evals impossible to do well. ([Hamel Husain, 2024-03-27](https://hamel.dev/blog/posts/fine_tuning_valuable.html), [Evals](evals.md))
2. **Push prompting as far as it goes.** Write a prompt, measure it, then add a few input-and-ideal-answer examples to the prompt and measure again on examples it hasn't seen. OpenAI now points developers to this instead of tuning. ([OpenAI docs: Model optimization](https://developers.openai.com/api/docs/guides/model-optimization))
3. **Use RAG for facts, tuning for behavior.** Meta's guidance is that tuning suits tone, style, format and narrow skills, and is usually not the way to add new knowledge; changing or cited knowledge belongs in retrieval. The two can be combined. ([Meta AI blog, 2024-08-07](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/))
4. **Collect a few hundred good examples.** Google's tuning docs suggest "100 examples or more" and say quality matters more than quantity; Meta reports gains from a few hundred on tasks where the base model starts weak. ([Google Cloud: Tuning](https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning), [Meta AI blog](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/))
5. **Check where you can actually tune.** As of 2026-12-29, OpenAI's self-serve fine-tuning is closed and the Gemini API has no tunable model; Google offers tuning of Gemini on its cloud platform instead, and open-weight models can be tuned anywhere. ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations), [Gemini API: Fine-tuning](https://ai.google.dev/gemini-api/docs/model-tuning), [Google Cloud: Tuning](https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning))

## Going deeper
**Kinds of tuning** (as of 2026-12-20): supervised fine-tuning trains on input and ideal-output pairs; preference tuning trains on pairs of a better and a worse answer; reinforcement fine-tuning scores the model's own attempts with a grader or reward function. Google Cloud lists all three for Gemini, plus tuning for open models, embeddings and translation. ([Google Cloud: Tuning](https://docs.cloud.google.com/gemini/platform/models/tuning))

**Full vs parameter-efficient.** Full fine-tuning updates every weight, needs a lot of GPU memory and can make the model forget general skills. Parameter-efficient methods train a small add-on instead. LoRA is the common one; QLoRA also compresses the base model to 4-bit to cut memory further. ([Meta AI blog](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/))

**LoRA vs QLoRA, by Google's numbers:** QLoRA used about 75% less peak GPU memory; LoRA was about 66% faster and up to 40% cheaper; quality gains were similar. Pick QLoRA when memory, sequence length or batch size is the limit. ([Google Cloud: LoRA and QLoRA](https://docs.cloud.google.com/gemini/platform/models/tuning/lora-qlora))

**OpenAI's shutdown, in detail:** notice went out 2026-05-07; organizations that had never tuned lost access that day, those that hadn't used a tuned model in the past 60 days on 2026-07-02, and the API and dashboard closed on 2026-12-15. Existing fine-tuned models keep serving until their base model retires; job history is gone, though you can still download result files if you saved their IDs, and the training endpoints return HTTP 410. ([OpenAI deprecations](https://developers.openai.com/api/docs/deprecations))

**Gemini API:** no tunable model since Gemini 1.5 Flash-001 was deprecated in May 2025, with no stated plan to bring tuning back (page updated 2026-04-28). ([Gemini API: Fine-tuning](https://ai.google.dev/gemini-api/docs/model-tuning))

**Why it can pay off:** a tuned model needs shorter prompts, which cuts cost and latency per call, and a tuned small model can stand in for a large one on one task. ([Google Cloud: Tuning](https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning), [Meta AI blog](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/))

## What the pros say
- 2024-03-27: Hamel Husain argues fine-tuning is still valuable, mainly for syntax, style and rules, and that people who call it useless often build general assistants or developer tools where it rarely helps. Start with evals and prompting, and stop there if that works. ([hamel.dev](https://hamel.dev/blog/posts/fine_tuning_valuable.html))

## Further reading
- [To fine-tune or not to fine-tune](https://ai.meta.com/blog/when-to-fine-tune-llms-vs-other-techniques/), Meta AI blog (beginner)
- [Is fine-tuning still valuable?](https://hamel.dev/blog/posts/fine_tuning_valuable.html), Hamel Husain (beginner)
- [Model optimization](https://developers.openai.com/api/docs/guides/model-optimization), OpenAI docs (advanced)
- [Tuning introduction](https://docs.cloud.google.com/gemini/platform/models/capabilities/tuning), Google Cloud docs (advanced)
- [LoRA and QLoRA recommendations](https://docs.cloud.google.com/gemini/platform/models/tuning/lora-qlora), Google Cloud docs (advanced)
- [Evals](evals.md) and [RAG](rag.md), in this playbook (beginner)

## Changelog
- 2026-12-29: Rechecked against sources; added detail to the OpenAI shutdown. Google's list of tuning kinds could not be read this time, so it keeps its 2026-12-20 date.
- 2026-12-23: Rechecked against sources; no factual changes.
- 2026-12-20: Page created.
