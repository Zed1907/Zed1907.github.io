---
title: SmartTicket AI
subtitle: Support Ticket Routing & Auto-Resolution
order: 1
repo: "https://github.com/Zed1907"
stack: [Python, FastAPI, REST APIs, Endee Vector DB (HNSW), sentence-transformers, Ollama, Llama 3]
---

- Automated triage for **16,340 support tickets**, mapping unstructured ticket text to structured team categories via HNSW semantic search over 384-dimension embeddings with int8 quantization.
- Ran Llama 3 locally through Ollama to draft resolutions, with automatic fallback to vector-only matching whenever the model was slow or unavailable — so routing never stopped, and no ticket data left the environment.
- Scored routing confidence by majority vote across the top-K retrieved matches, escalating low-confidence tickets to a human instead of auto-assigning them.
