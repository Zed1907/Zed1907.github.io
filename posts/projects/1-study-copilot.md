---
title: Study Co-Pilot
subtitle: Citation-First RAG Study Assistant
order: 1
stack: [Python, FastAPI, ChromaDB, SQLite, Docker, JWT/PBKDF2, Google Gemini]
---

- Full-stack RAG app that ingests PDFs and YouTube lectures, chunks them with sentence-aware, page/timestamp-preserving logic, and indexes each chunk in a per-study-set ChromaDB collection for isolated retrieval.
- Two-tier answer pipeline: a short pointer response with clickable citations to the exact PDF page or video timestamp, then an on-demand full explanation — plus a mock mode that runs the whole retrieval + citation flow with no LLM API key.
- Built authentication from the ground up (PBKDF2-HMAC-SHA256 hashing, hand-rolled HMAC-signed JWTs) over a SQLite-backed FastAPI, containerized with Docker; end-to-end smoke test covering register, login, ingest, query, citation logging, and cross-user isolation.
