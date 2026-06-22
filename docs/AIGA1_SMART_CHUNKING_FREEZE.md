\# AIGA1 — Smart Chunking Design Freeze



STATUS:

APPROVED FOR IMPLEMENTATION



Purpose:



Improve chunk quality before embeddings are generated.



Current State:



Character-Based Chunking



Example:



Document

↓



Docum

ent



Issues:



\* Words split across chunks

\* Sentences split across chunks

\* Reduced embedding quality

\* Reduced retrieval quality

\* Reduced context quality



\---



Target State



Word-Aware Chunking



Example:



Document

↓



Document



No word splitting



\---



Architecture



Knowledge Document

↓

Document Loader

↓

Document Normalizer

↓

Smart Chunker

↓

Chunks

↓

Embeddings

↓

Vector Database

↓

Retrieval



\---



Smart Chunking Rules



Rule 1



Never split words across chunk boundaries.



Bad:



Knowled

ge



Good:



Knowledge



\---



Rule 2



Prefer whitespace boundaries.



Chunk boundary should be moved to the nearest space.



\---



Rule 3



Preserve sentence readability whenever possible.



Preferred:



Sentence 1.

Sentence 2.



Avoid:



Sentence 1.

Senten



\---



Rule 4



Chunk size remains configurable.



Default:



300 characters



Future:



500

750

1000



\---



Rule 5



Chunk ordering must be preserved.



Chunk 1

Chunk 2

Chunk 3



must remain in original document order.



\---



MVP Scope



Included:



\* Word-aware chunking

\* Configurable chunk size

\* Ordered chunks



Excluded:



\* Semantic chunking

\* Paragraph chunking

\* Heading-aware chunking

\* Overlapping chunks

\* Recursive chunking



These may be implemented later.



\---



Success Criteria



1\. No word splitting.

2\. Chunks remain readable.

3\. Chunk ordering preserved.

4\. Existing pipeline continues to work.

5\. Better embedding readiness.



\---



Future Enhancements



Version 2



\* Sentence-aware chunking



Version 3



\* Paragraph-aware chunking



Version 4



\* Heading-aware chunking



Version 5



\* Semantic chunking



Version 6



\* Overlapping chunks



\---



Status



FROZEN



Reference:



AIGA1

Commit #3

Add Document Normalization Layer



