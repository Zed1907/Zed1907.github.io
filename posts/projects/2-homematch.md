---
title: HomeMatch
subtitle: LLM-Powered Property Recommendation Engine
order: 2
stack: [Python, LangChain, OpenAI API, ChromaDB, Structured output parsing]
---

- Generated **100 structured property listings** through the OpenAI API, parsed the free-text output into validated records in a ChromaDB vector store, and ranked the top-3 matches for each buyer profile using LangChain semantic search.
- Kept all 100 recommendations factually accurate by constraining the prompt to carry price, size, and room values through unchanged, then validating the generated text back against the source records.
