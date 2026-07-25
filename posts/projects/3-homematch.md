---
title: HomeMatch
subtitle: LLM-Powered Property Recommendation Engine
order: 3
stack: [Python, LangChain, OpenAI API, ChromaDB, Structured output]
---

- End-to-end pipeline generating structured property listings via the OpenAI API, parsing free-text output into discrete records, and persisting them to file and a ChromaDB vector store.
- Semantic search over embeddings matches buyer preference profiles to the top-3 closest listings, then rewrites each match into a personalized recommendation via prompt-constrained calls that preserve factual fields (price, size, rooms) without alteration.
