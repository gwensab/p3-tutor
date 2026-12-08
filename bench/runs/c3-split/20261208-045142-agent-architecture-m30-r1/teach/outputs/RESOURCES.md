# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for O3. Use for: context rot, compaction, clearing tool results, note-taking, just-in-time retrieval.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  Use for: what counts toward the window, what happens when it overflows.
- [Claude docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  Use for: the API is stateless by default; history is resent each call.
- [Anthropic: Contextual Retrieval](https://www.anthropic.com/news/contextual-retrieval)
  Use for: chunking, embeddings, BM25 keyword search, top-K, when to skip retrieval (2024 figures).
- [Claude docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Use for: definition of a token and rough size.

## Wisdom (Communities)

- [Letta community forum](https://forum.letta.com/categories)
  Forum with an Agent Design category (run by a framework vendor). Use for: critique of a memory design.
