# RAG Document Template

## Purpose

Explain what knowledge this retrieval system provides and why it exists.

## Data Sources

- Source 1
- Source 2

## Source Ownership

- Team or person responsible for content quality
- Team or person responsible for ingestion

## Ingestion Pipeline

1. Load raw source
2. Parse and normalize content
3. Clean and deduplicate
4. Chunk content
5. Enrich metadata
6. Generate embeddings
7. Index into retrieval storage

## Chunking Strategy

- Chunk unit
- Target size
- Overlap
- Special handling for tables, code, or headings

## Metadata Schema

- `source_id`
- `title`
- `section`
- `updated_at`
- `access_level`
- `tags`

## Embedding Strategy

- Embedding model
- Versioning approach
- Re-index triggers

## Retrieval Strategy

- Query preprocessing
- Initial recall method
- Filtering
- Top-k selection

## Reranking Strategy

- Reranker model or heuristic
- Tie-breaking rules

## Context Assembly

- Max chunks
- Ordering logic
- Prompt insertion format

## Access Control

- Permission filtering rules
- Tenant or user isolation rules

## Update Policy

- Refresh schedule
- Event-based re-index triggers
- Deletion handling

## Evaluation

- Evaluation dataset
- Metrics
- Pass threshold
- Known failure classes

## Known Limitations

- Limitation 1
- Limitation 2
