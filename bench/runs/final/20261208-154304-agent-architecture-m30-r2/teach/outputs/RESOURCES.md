# Agent architecture Resources

## Knowledge

- [Anthropic Engineering: "Effective context engineering for AI agents"](https://anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  Primary source for context and memory: context rot, compaction, note-taking, just-in-time retrieval.
- [Claude docs: Context windows](https://platform.claude.com/docs/en/build-with-claude/context-windows)
  What counts toward the window and what happens when it overflows.
- [Claude docs: Working with messages](https://platform.claude.com/docs/en/build-with-claude/working-with-messages)
  The API is stateless by default; the app resends the history.
- [Claude docs: Memory tool](https://platform.claude.com/docs/en/agents-and-tools/tool-use/memory-tool)
  Files that persist between sessions, stored by your application.
- [Claude docs: Glossary](https://platform.claude.com/docs/en/about-claude/glossary)
  Definitions of token, context window and RAG.
- [LangChain docs: Memory overview](https://docs.langchain.com/oss/python/concepts/memory)
  Short-term (one thread) versus long-term (across sessions) memory.
- [Anthropic: "Contextual retrieval"](https://www.anthropic.com/news/contextual-retrieval)
  Chunking, keyword (BM25) and embedding search; use for finding the right manual page.

## Wisdom (Communities)

- [LangChain Forum](https://forum.langchain.com/)
  Discussion of building agents; use for critique of a memory design.
