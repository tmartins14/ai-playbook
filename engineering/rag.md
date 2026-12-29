# RAG
Last checked: 2026-12-28 · Level: everyone → builders

## In plain English
RAG stands for "retrieval-augmented generation". Before the AI answers, a search step finds the few passages from your own documents that look relevant and pastes them in with your question, so the answer comes from your material and not only from what the model learned in training. It's how "chat with your files" and company help bots work. The answer can only be as good as what the search finds: if the right passage isn't retrieved, the AI will guess or say it doesn't know. For small collections, you often don't need RAG at all, because the whole thing fits in the AI's context.

## When you'd use it
- A help bot that answers from your company's policies and manuals, with links to the page it used.
- Searching years of meeting notes or contracts that are far too long to paste into one chat.
- Asking questions across a big folder of reports where you don't know which file has the answer.

## Doing it well
1. **Check whether you need it.** If your material is under about 200,000 tokens (roughly 500 pages), Anthropic suggests putting all of it in the prompt instead, with prompt caching to keep cost and speed down. ([Anthropic Engineering, 2024-09-19](https://www.anthropic.com/engineering/contextual-retrieval))
2. **Start with a managed tool.** OpenAI's file search and Gemini's File Search chunk, embed and index your files for you and return citations, so you can test the idea before building a pipeline. ([OpenAI docs: Retrieval](https://developers.openai.com/api/docs/guides/retrieval), [Gemini API: File search](https://ai.google.dev/gemini-api/docs/file-search))
3. **Use both meaning and keyword search.** Embedding search finds passages that mean the same thing in different words; keyword search (BM25) catches exact terms such as error codes and product names. Anthropic found combining them cut retrieval failures further than embeddings alone. ([Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval))
4. **Give each chunk its context.** A chunk that says "revenue grew 3%" is useless without the company and quarter. Adding a short note on where each chunk came from before indexing is the idea behind Anthropic's "contextual retrieval". ([Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval))
5. **Show sources.** Ask for citations so readers can check the passage the answer came from. Gemini's File Search, for example, returns the file name and page number for each cited chunk. ([Gemini API: File search](https://ai.google.dev/gemini-api/docs/file-search))
6. **Test the search on its own.** Before judging answers, check whether the right passages come back for a set of real questions. ([Hamel Husain and Shreya Shankar](https://hamel.dev/blog/posts/evals-faq/how-should-i-approach-evaluating-my-rag-system.html))

## Going deeper
**The pipeline:** split documents into chunks, turn each chunk into an embedding (a list of numbers that captures meaning), store them in a vector store, embed the user's question, fetch the closest chunks, optionally rerank them, and pass the best ones to the model. ([OpenAI docs: Retrieval](https://developers.openai.com/api/docs/guides/retrieval), [Gemini API: File search](https://ai.google.dev/gemini-api/docs/file-search))

**Contextual retrieval, by the numbers** (Anthropic, 2024-09-19, measured as top-20 retrieval failures): contextual embeddings cut failures by 35%; adding contextual BM25 by 49%; adding a reranker by 67%. Passing 20 chunks beat 5 or 10 in their tests. With prompt caching, generating the context notes cost about $1.02 per million document tokens. ([Anthropic Engineering](https://www.anthropic.com/engineering/contextual-retrieval))

**Knobs that matter** (as of 2026-12-28):
- **Chunk size and overlap.** Both are configurable in the managed tools. OpenAI splits files into 800-token chunks with 400 overlap unless you change it; Gemini's docs show 200 with 20 as an example. Test on your own data. ([OpenAI docs](https://developers.openai.com/api/docs/guides/retrieval), [Gemini API](https://ai.google.dev/gemini-api/docs/file-search))
- **Metadata filters.** Tag files (team, date, product) and filter before searching, so results come from the right subset. ([OpenAI docs](https://developers.openai.com/api/docs/guides/retrieval))
- **Query rewriting.** OpenAI's search can rewrite a chatty question into a better search query. ([OpenAI docs](https://developers.openai.com/api/docs/guides/retrieval))
- **Embedding model.** Anthropic doesn't make one; its docs point to Voyage AI and list dataset domain, speed and customization as the things to weigh. ([Claude docs: Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings))

**Costs and limits** (as of 2026-12-28; Gemini from a copy of the page fetched in early November): OpenAI vector storage is free up to 1 GB, then $0.10 per GB per day, and search returns 10 results by default, up to 50. Gemini File Search storage and query embeddings are free; you pay for embeddings at indexing time and for retrieved text as normal input tokens. ([OpenAI docs](https://developers.openai.com/api/docs/guides/retrieval), [Gemini API](https://ai.google.dev/gemini-api/docs/file-search))

**Evaluating it:** score retrieval as search, with recall@k (did the right passages make the top k), precision@k and MRR (how high the first right passage ranks). Then judge the answers: is each one supported by the retrieved text, and does it address the question. You can build a test set by pulling facts from your documents and writing questions they answer. See [Evals](evals.md). ([Hamel Husain and Shreya Shankar](https://hamel.dev/blog/posts/evals-faq/how-should-i-approach-evaluating-my-rag-system.html))

## What the pros say
- 2025-06-10 (updated 2026-09-01): Hamel Husain and Shreya Shankar say to debug retrieval first with search metrics, then grade generation with model judges checked against human labels. ([hamel.dev](https://hamel.dev/blog/posts/evals-faq/how-should-i-approach-evaluating-my-rag-system.html))

## Further reading
- [Introducing Contextual Retrieval](https://www.anthropic.com/engineering/contextual-retrieval), Anthropic Engineering (advanced)
- [Retrieval guide](https://developers.openai.com/api/docs/guides/retrieval), OpenAI docs (advanced)
- [File search](https://ai.google.dev/gemini-api/docs/file-search), Gemini API docs (advanced)
- [Embeddings](https://platform.claude.com/docs/en/build-with-claude/embeddings), Claude docs (advanced)
- [How should I approach evaluating my RAG system?](https://hamel.dev/blog/posts/evals-faq/how-should-i-approach-evaluating-my-rag-system.html), Hamel Husain and Shreya Shankar (advanced)
- [Context](context.md), why stuffing everything in has limits too (beginner)

## Changelog
- 2026-12-28: Re-checked against sources. Replaced OpenAI's example chunk setting with its actual default (800 tokens, 400 overlap). The Gemini File Search page was again a copy from early November.
- 2026-12-22: Re-checked against sources; no facts changed. The Gemini File Search page could only be read as a copy from early November.
- 2026-12-19: Page created.
