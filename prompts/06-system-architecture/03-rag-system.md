## RAG System Architecture

**Purpose**: Design Retrieval-Augmented Generation systems for domain-specific Q&A.

**Prompt**:
```
Design a RAG (Retrieval-Augmented Generation) system for:

Domain: {{domain}}
Content corpus: {{corpus_description}}
Document count: {{document_count}}
Document types: {{document_types}} (PDF, HTML, markdown, plain text)
Update frequency: {{update_frequency}}
Query types: {{query_types}} (factual, comparative, analytical)

Architecture components:

1. Document Ingestion Pipeline
   - Document parsing and cleaning
   - Chunking strategy (chunk size, overlap, splitting logic)
   - Metadata extraction
   - Document versioning

2. Embedding & Indexing
   - Embedding model selection (text-embedding-3, voyage, cohere)
   - Vector index configuration (IVF, HNSW, full scan)
   - Hybrid search setup (dense + sparse)
   - Multi-tenancy considerations

3. Retrieval Strategy
   - Query rewriting/enhancement
   - Retrieval methods (semantic, keyword, hybrid)
   - Re-ranking approach
   - Retrieval quality metrics (hit rate, MRR, NDCG)

4. Generation Pipeline
   - Context window management
   - Prompt template (system prompt + retrieved context + query)
   - Citation/attribution format
   - Response quality checks

5. Evaluation
   - Retrieval evaluation (relevance, precision, recall)
   - Generation evaluation (faithfulness, completeness)
   - Human evaluation framework
   - A/B test methodology

6. Production Considerations
   - Latency optimization (caching, pre-computation)
   - Cost management (embedding cache, tiered retrieval)
   - Monitoring (retrieval quality drift)
   - Feedback loop (user ratings → improvement)

Output as a complete RAG architecture specification.
```
