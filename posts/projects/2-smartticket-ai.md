---
title: SmartTicket AI
subtitle: Support Ticket Routing & Auto-Resolution
order: 2
stack: [Python, FastAPI, REST, Endee Vector DB, Llama 3, SentenceTransformers]
---

- FastAPI REST backend that ingests, transforms, and routes 16,340 support tickets, mapping unstructured ticket text to structured categories via semantic search (vector DB, cosine similarity, int8 quantization).
- Graceful degradation: LLM-based resolution with automatic fallback to vector-only matching on failure, and confidence scoring via majority vote across retrieved matches.
- Debugged embedding and retrieval failures by tracing API calls end-to-end through ingestion, vector search, and response layers.
