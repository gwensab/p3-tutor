# Agent architecture Resources

## Knowledge

- [Effective context engineering for AI agents (Anthropic Engineering)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context: context rot, compaction, note-taking, just-in-time retrieval. Use for: deciding what goes in the context.
- [Context windows (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens on overflow. Use for: limits.
- [Working with messages (Claude Platform Docs)](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; you resend the history. Use for: what is kept between calls.
- [Pricing (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/pricing)
  Input and output tokens, including tool definitions and results. Use for: cost per request.
- [Glossary (Claude Platform Docs)](https://platform.claude.com/docs/en/about-claude/glossary)
  Token and context window definitions.
- [Memory overview (LangChain Docs)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one thread) versus long-term (across sessions) memory.
- [Contextual Retrieval (Anthropic)](https://anthropic.com/research/contextual-retrieval)
  Chunking, embeddings, BM25, top-K, and when to skip retrieval. Use for: searching the machine manuals.

## Wisdom (Communities)

- None chosen yet.

## Gaps

- A high-trust community for agent builders.
