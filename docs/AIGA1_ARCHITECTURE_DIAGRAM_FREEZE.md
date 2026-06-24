\# AIGA1 — Architecture Diagram Freeze



AI Generalist Accelerator (AIGA) Portfolio Project



STATUS:

APPROVED



Purpose



Define the final architecture diagram for the MVP release.



\---



Architecture Diagram



User

&#x20; ↓

Streamlit UI

&#x20; ↓

RAG Pipeline

&#x20; ↓

Semantic Search

&#x20; ↓

Embedding Generator

&#x20; ↓

ChromaDB Vector Store

&#x20; ↓

Retrieved Context

&#x20; ↓

Context Assembler

&#x20; ↓

llama3.2:1b

&#x20; ↓

Grounded Response

&#x20; ↓

Answer Display



\---



Knowledge Ingestion Flow



Knowledge Document

&#x20; ↓

Document Loader

&#x20; ↓

Document Normalizer

&#x20; ↓

Smart Chunker

&#x20; ↓

nomic-embed-text

&#x20; ↓

ChromaDB



\---



Technology Stack



Frontend:

\- Streamlit



LLM:

\- Ollama

\- llama3.2:1b



Embeddings:

\- nomic-embed-text



Vector Database:

\- ChromaDB



Language:

\- Python



\---



Status



FROZEN



Reference



AIGA1



AI Generalist Accelerator (AIGA) Portfolio Project

