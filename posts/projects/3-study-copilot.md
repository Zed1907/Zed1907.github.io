---
title: Study Co-Pilot
subtitle: Citation-First RAG Study Assistant
order: 3
stack: [Python, FastAPI, ChromaDB, SQLite, Docker, GitHub Actions, JWT/PBKDF2, Google Gemini API]
---

- Built a RAG pipeline over PDFs and YouTube lectures where every generated answer links back to the exact PDF page or video timestamp it came from — so nothing needs checking by hand.
- Wrote sentence-aware chunking that preserves page and timestamp metadata, gave each study set its own isolated ChromaDB collection, and secured multi-tenant access with PBKDF2-HMAC-SHA256 hashing and HMAC-signed JWTs in a Dockerized FastAPI service.
- Added a retrieval eval to CI covering **10 checkpoints across 9 API endpoints** on every push via GitHub Actions, asserting that the correct source page wins and that no user can reach another's data.
