# Submission — Pyxon AI Entry Task (Document Parser + RAG-ready Retrieval)

## Summary
This submission implements an AI-powered document ingestion and retrieval pipeline designed for RAG systems.  
It supports PDF/DOCX/TXT parsing, automatic chunking strategy selection (fixed/dynamic/hybrid), Arabic language support including diacritics (harakat), dual storage (SQLite + FAISS), and a benchmark suite to evaluate retrieval quality.



## Contact Information (REQUIRED)
 Email: [malakawad11211@gmail.com]  
 Phone: [00966564373578]



## Demo Link (REQUIRED)
 Live Demo: [(https://malakmohammed11-pyxon-ai-demo2.hf.space/?logs=container&__theme=system&deep_link=W_VcK4KZj2g)]



## Features Implemented
- [x] Document parsing: PDF / DOCX / TXT
- [x] Content-aware chunking strategy selection
- [x] Fixed chunking + overlap
- [x] Dynamic paragraph-based chunking
- [x] Hybrid fallback for oversized blocks
- [x] Vector DB: FAISS (semantic search)
- [x] SQL DB: SQLite (metadata + chunk text)
- [x] Arabic support with diacritics preserved by default
- [x] Optional query-time normalization for improved matching
- [x] Benchmark suite with Recall@K and MRR + reports
- [x] RAG integration ready API: ingest/query



## Architecture
### Components
1. *Parsers*
   - PDF via pypdf (per-page extraction)
   - DOCX via python-docx (per-paragraph extraction)
   - TXT via native read

2. *Smart Chunking*
   - *Fixed:* size-limited chunks with overlap
   - *Dynamic:* merges paragraphs and respects heading hints
   - *Hybrid:* dynamic chunking + fixed splitting for long paragraphs
   - *Auto-decider:* selects strategy based on structure signals (block count, average block length, newline density)

3. *Storage*
   - *SQLite*: documents, chunks, ingestion runs (audit-friendly + easy setup)
   - *FAISS*: vector index using cosine similarity (fast offline retrieval)

4. *Retrieval*
   - Embedding-based semantic search
   - Returns chunks with metadata for grounding in RAG


## Architecture Decisions & Trade-offs
- *SQLite* chosen for simplicity and portability (easy reviewer setup).  
  Trade-off: not ideal for heavy concurrency.
- *FAISS* chosen for fast local semantic search with no external dependencies.  
  Trade-off: not distributed like managed vector DBs.
- Arabic diacritics are *preserved at ingestion* to avoid altering original meaning.  
  Optional query-time normalization is provided to improve matching when needed.



## Benchmark
Benchmark dataset format: JSONL where each line includes:
- query
- must_contain: a lightweight ground-truth signal
- normalize flag (optional)

Metrics:
- *Recall@K*
- *MRR@K*

Reports generated:
- reports/benchmark_report.md
- reports/benchmark_results.csv



## Benchmark Results
Paste results from: reports/benchmark_report.md

Example:
- Recall@5: X.XXX  
- MRR@5: X.XXX  



## How to Run (Local)
### Setup
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
pip install -r requirements.txt