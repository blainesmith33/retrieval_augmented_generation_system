# RAGS Reconstruction Scope and Donor Inventory

Status: initial reconstruction inventory; no source promotion authorized  
Prepared: 2026-08-25

This document establishes the first reconstruction boundary for the canonical **Retrieval Augmented Generation System (RAGS)** repository.

The goal is not to create another independent RAG implementation. The goal is to recover, reconcile, and consolidate reusable RAG infrastructure that historically became scattered across CICS, Engineering RAG, `rag_project`, corpus-control experiments, and runtime/data trees.

## 1. Canonical responsibility

RAGS owns **generic retrieval-augmented-generation machinery** that can be reused by multiple projects.

It may own reusable implementations and contracts for:

- source registration;
- portable provenance and content identity;
- generic document/manfiest interfaces;
- chunk record and chunking-framework contracts;
- embedding generation;
- embedding manifests and row-to-chunk binding;
- lexical retrieval;
- dense retrieval;
- hybrid retrieval and ranking;
- vector-store interfaces;
- Qdrant adapters;
- retrieval-result contracts;
- deterministic corpus/build verification;
- validation and integrity checking;
- evaluation/regression infrastructure;
- generic evidence-sufficiency/abstention primitives;
- portable build receipts;
- runtime/generated-data separation.

RAGS does **not** own the semantic meaning of every corpus that consumes it.

## 2. Consumer boundaries

### CICS

CICS remains responsible for conversation-domain behavior, including:

- ChatGPT/export interpretation;
- conversation/message semantics;
- conversation provenance and continuity;
- decisions, reversals, contradictions, tasks, and timelines;
- CICS project/entity continuity;
- CICS-specific retrieval policy and interpretation;
- artifact governance.

CICS may provide RAGS with normalized documents/messages and domain policy, then consume retrieved evidence. It must not maintain a second generic embedding/index/retrieval engine.

### Engineering RAG Corpus

Engineering RAG remains responsible for:

- engineering source registries;
- source authority/provenance policy;
- engineering-specific parser implementations;
- engineering document/chunking profiles;
- engineering evaluation questions and holdouts;
- engineering evidence-sufficiency policy;
- source-promotion decisions;
- external engineering corpus data.

Reusable indexing, embedding, retrieval, manifest, validation, and build infrastructure should migrate to or depend on RAGS where it is genuinely domain-neutral.

## 3. Known historical donor lineages

The following donor groups are established from the CICS reconstruction evidence, Project_Cleanup reports, and the current Engineering RAG project description.

### D1 — Historical `rag_project/cics/`

Historical location:

```text
/home/deck/Old-Drive-Import/Additional-Top-Level/Project_repositories/rag_project/cics/
```

Known recovered components include:

```text
config/paths.json
runtime/chat_embedding_checkpoint.json
runtime/embedding_checkpoint.json
schemas/entity_schema.json
scripts/arena_mode.sh
scripts/build_authoritative_registry.py
scripts/chunk_chat_corpus.py
scripts/chunk_coding_corpus.py
scripts/create_embeddings.py
scripts/embedding_guard.sh
scripts/extract_projects.py
scripts/load_chat_embeddings_to_qdrant.py
scripts/normalize_projects.py
scripts/qualify_projects.py
scripts/query_chat_rag.py
```

Preliminary RAGS disposition:

| Component | Preliminary ownership/disposition |
|---|---|
| `create_embeddings.py` | **RAGS ADAPT candidate** — real resumable SentenceTransformer/memmap implementation; must replace filesystem-order row authority with explicit manifests. |
| `load_chat_embeddings_to_qdrant.py` | **RAGS ADAPT candidate** — Qdrant persistence concept is generic; chat-specific payload/path assumptions must be removed. |
| `query_chat_rag.py` | **RAGS ADAPT candidate** — generic retrieval intent, but current implementation is chat-specific and internally incompatible with the loader. |
| `chunk_chat_corpus.py` | **CICS/domain donor first** — useful segmentation logic may inform a generic framework, but chat semantics/policy belong to CICS. |
| `chunk_coding_corpus.py` | **REJECT as canonical RAGS chunker** — naive generic text splitter and duplicate of an older CICS script. Preserve only as evidence/baseline. |
| `build_authoritative_registry.py` | **CICS/registry-domain donor**, not generic RAGS core. |
| `entity_schema.json` | **CICS/registry-domain donor**, not generic RAGS core unless a future shared evidence-entity interface is separately designed. |
| `extract_projects.py`, `normalize_projects.py`, `qualify_projects.py` | **REJECT** — historical heuristic project-registry lineage that produced false positives. |
| `config/paths.json` | **REJECT** — machine-specific historical configuration. |
| embedding checkpoints | **RUNTIME ONLY**. |
| `arena_mode.sh` | **HISTORICAL/CONVENIENCE ONLY**. |
| `embedding_guard.sh` | **HISTORICAL/RUNTIME OPERATIONS ONLY**; resource-control ideas may inform deployment tooling, but the script is not product core. |

### D2 — Historical `rag_project/cics_v2/`

Historical location:

```text
/home/deck/Old-Drive-Import/Additional-Top-Level/Project_repositories/rag_project/cics_v2/
```

Known recovered components:

```text
audit_report.json
audit_report.py
canonical_control_layer_config.json
determinism_verifier.py
directory_builder.py
hashing.py
manifest_builder.py
metadata_schema_v1.json
metadata_validator.py
```

Preliminary RAGS disposition:

| Component | Preliminary ownership/disposition |
|---|---|
| `hashing.py` | **RAGS ADAPT candidate** — BLAKE3 content/config/manifest hashing is generic; absolute-path document identity must be rejected. |
| `manifest_builder.py` | **RAGS ADAPT candidate** — deterministic manifest construction is generic; absolute-path identity/order must be replaced with portable records. |
| `determinism_verifier.py` | **RAGS KEEP/ADAPT candidate** — repeat-build byte comparison is generic and valuable. |
| `metadata_validator.py` | **RAGS ADAPT candidate** — validation belongs in shared infrastructure, but the recovered validator only enforced a subset of JSON Schema. |
| `audit_report.py` | **RAGS ADAPT candidate** — generic integrity/audit reporting concept, currently tied to one corpus schema. |
| `directory_builder.py` | **DOMAIN-SPECIFIC / ADAPT ONLY IF GENERALIZED** — the recovered engineering taxonomy must not become universal RAGS structure. |
| `canonical_control_layer_config.json` | **DESIGN DONOR** — contains useful deterministic-policy concepts but mixes engineering-specific taxonomy with generic control rules. |
| `metadata_schema_v1.json` | **ENGINEERING-RAG/domain donor** — schema fields and enums are engineering-corpus-specific, not universal RAGS authority. |
| `audit_report.json` | **GENERATED/HISTORICAL ONLY**. |

### D3 — Historical `cics_v2/` corpus tree

Historical location:

```text
/home/deck/Old-Drive-Import/Additional-Top-Level/Project_repositories/cics_v2/
```

Known scale from reconstruction evidence:

- approximately 27.73 GB;
- approximately 672,937 files;
- dominated by technical documentation, hardware, cloud, database, AzerothCore, and acquired engineering-source material;
- includes third-party repositories and transformed corpus state.

Disposition:

- **DO NOT copy wholesale into RAGS Git**;
- treat as corpus/evidence/runtime history;
- inspect only compact registries, manifests, policies, reusable transformation logic, and provenance metadata;
- many source families are more naturally Engineering-RAG evidence than generic RAGS implementation.

### D4 — Historical `rag_sources/`

Historical location:

```text
/home/deck/Old-Drive-Import/Additional-Top-Level/Project_repositories/rag_sources/
```

Known scale:

- approximately 4.07 GB;
- approximately 46,537 files;
- largely acquisition/clean-ingest staging and corpus inventories;
- overlaps heavily with historical coding/engineering corpus sources.

Disposition:

- **CORPUS/EVIDENCE**, not canonical RAGS source;
- inspect acquisition registries, transformation manifests, source provenance, and reusable tooling only;
- do not vendor acquired source trees into RAGS.

### D5 — Transitional generic contracts currently in CICS

Current repository:

```text
blainesmith33/chat_intelligence_and_continuity_system
```

The first controlled CICS source promotion created several generic-looking contracts before the RAG boundary was corrected.

Known transitional candidates include:

```text
src/cics/provenance/hashing.py
src/cics/provenance/identity.py
schemas/source_record_v1.json
schemas/document_record_v1.json
schemas/chunk_record_v1.json
schemas/embedding_manifest_record_v1.json
schemas/vector_payload_v1.json
```

Preliminary disposition:

- **RAGS migration/reconciliation candidates** where the semantics are genuinely domain-neutral;
- CICS `message_record_v1` remains CICS-oriented unless a broader normalized-unit abstraction is deliberately designed;
- artifact schemas remain CICS artifact-governance responsibility;
- entity schemas remain CICS/knowledge-registry responsibility unless explicitly generalized later;
- do not delete transitional CICS copies until the shared RAGS contract is accepted and CICS has a stable dependency/interface.

### D6 — Current `engineering-rag-corpus`

Current repository:

```text
blainesmith33/engineering-rag-corpus
```

The current GitHub repository primarily contains a detailed README, while that README describes a richer local pilot implementation and external data area.

The documented pilot already defines or exercises:

- immutable source acquisition;
- deterministic normalization;
- multiple structural chunking profiles;
- local embedding generation;
- dense retrieval;
- lexical retrieval;
- hybrid retrieval with reciprocal-rank fusion;
- provenance/authority metadata;
- retrieval evaluation;
- evidence-sufficiency/abstention testing;
- validation gates;
- external-data separation.

Preliminary disposition:

- Engineering-specific parsers, chunk profiles, source authority, evaluation datasets, and domain rules **remain Engineering RAG**;
- generic implementations of embedding, indexing, lexical/dense/hybrid retrieval, manifests, build validation, deterministic infrastructure, and generic abstention primitives are **RAGS donor candidates**;
- the local implementation must be inventoried before any code is moved or rewritten.

## 4. Explicit non-donors / boundary exclusions

The following must not be absorbed into RAGS merely because they historically lived near RAG data:

- CICS artifact lifecycle/governance code;
- CICS project/entity registry logic;
- CICS conversation semantics;
- PEIS planning/orchestration code;
- KGI governance code unless a separate shared interface decision is made;
- Engineering-RAG domain authority/taxonomy;
- acquired third-party repositories;
- raw/private chat exports;
- generated chunks;
- embedding matrices;
- Qdrant database state/WAL;
- model weights;
- runtime checkpoints;
- virtual environments;
- caches/logs;
- machine-specific source paths and secrets.

## 5. Initial canonical subsystem hypothesis

No source tree is authorized yet, but the donor evidence suggests the eventual generic system will likely need boundaries similar to:

```text
RAGS
├── config
├── provenance / identity
├── source registry / manifests
├── normalization interfaces
├── chunking framework
├── embeddings
├── lexical index
├── vector stores
├── retrieval / ranking
├── evaluation / abstention
├── validation / determinism / audit
└── consumer interfaces
```

This is a hypothesis to guide donor classification, not permission to implement missing pieces.

## 6. Reconstruction order

The next work should proceed in this order:

1. inventory all accessible historical/current RAG implementation trees;
2. preserve compact donor snapshots/manifests for reusable source files;
3. classify every recovered component as KEEP, ADAPT, DOMAIN-SPECIFIC, REJECT, RUNTIME/GENERATED, or HISTORICAL ONLY;
4. reconcile duplicated generic contracts currently present in CICS and Engineering RAG;
5. define portable shared RAGS contracts and consumer interfaces;
6. promote recovered generic components in dependency order;
7. make CICS and Engineering RAG consume the shared interfaces;
8. only after salvage is complete identify genuinely missing RAGS implementation.

## 7. Immediate evidence gap

The largest remaining evidence gap is the **current local Engineering RAG implementation** and any local-only RAG repositories/directories not represented on GitHub.

Before code promotion, obtain a deterministic file-level inventory of:

```text
/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/engineering-rag-corpus/
```

and relevant historical RAG implementation pockets under:

```text
/home/deck/Old-Drive-Import/Additional-Top-Level/Project_repositories/
```

The scan should distinguish project-controlled source/config/schema/test files from generated data, source corpora, nested third-party Git worktrees, virtual environments, and caches.

## 8. Gate

Until the donor inventory is complete enough to compare current Engineering RAG implementation with the recovered D1/D2 lineages and transitional CICS contracts:

- do not create a new generic RAG implementation from scratch;
- do not copy whole historical trees;
- do not migrate/delete CICS transitional contracts yet;
- do not convert Engineering RAG into the shared core;
- do not assume historical directory placement establishes ownership.

The next reconstruction task is **local donor inventory and component comparison**.