# Agent architecture Resources

## Knowledge

- [Article: "Effective context engineering for AI agents" (Anthropic)](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Context, context rot, compaction, note-taking, just-in-time retrieval. Primary source for O3.
- [Docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window, overflow behavior, prompt caching vs. window space. One provider's rules.
- [Docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless; the full history is sent each time.
- [Docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Tokens, context window, RAG.
- [Docs: Memory overview (LangGraph)](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term vs. long-term memory, profile vs. collection, when to write.
- [Article: "Introducing Contextual Retrieval" (Anthropic)](https://anthropic.com/engineering/contextual-retrieval)
  Keyword (BM25) and embedding search, chunks losing context, when to skip retrieval. Use for: the manual search design.
- [Guide: RAG chunking phase (Microsoft)](https://learn.microsoft.com/azure/architecture/ai-ml/guide/rag/rag-chunking-phase)
  Chunk sizes and splitting methods. Use for: preparing the machine manuals.

## Wisdom (Communities)

- [Hugging Face forums, Intermediate](https://discuss.huggingface.co/c/intermediate/6)
  General technical forum. Use for: feedback on a memory or retrieval plan.
