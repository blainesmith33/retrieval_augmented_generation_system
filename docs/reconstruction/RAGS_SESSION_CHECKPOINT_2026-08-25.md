# RAGS Session Checkpoint — 2026-08-25

Status: **CONSOLIDATION PAUSED AT CLEAN HANDOFF POINT**

This checkpoint records the exact state of the shared RAG consolidation so work can resume later without reconstructing the conversation or re-deciding repository ownership.

## Canonical shared RAG repository

GitHub:

`blainesmith33/retrieval_augmented_generation_system`

Local:

`/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/retrieval_augmented_generation_system/`

This repository is the canonical home for **generic reusable RAG implementation**.

The current task is **consolidation of existing RAG work, not design of a new RAG system**.

## Boundary decision

CICS and Engineering RAG are consumers/domain owners. They must not independently own generic RAG machinery.

### Shared RAGS owns generic implementation such as

- generic hashing/provenance used by RAG builds;
- source/document/chunk manifest machinery;
- generic chunking framework primitives;
- embedding generation and embedding manifests;
- lexical retrieval;
- dense retrieval;
- hybrid ranking;
- vector-store/Qdrant mechanics;
- generic retrieval evaluation;
- deterministic validation/audit/build verification;
- domain-neutral abstention/evidence-sufficiency primitives.

### CICS retains

- conversation/chat semantics and parsing;
- continuity/intelligence behavior;
- decisions, reversals, contradictions, tasks, timelines;
- CICS-specific project/entity continuity;
- CICS-specific retrieval interpretation;
- artifact governance.

### Engineering RAG retains

- engineering source authority/provenance policy;
- AzerothCore and other engineering-specific parsers;
- engineering-specific chunking profiles;
- domain evaluation questions/holdouts;
- engineering-specific evidence sufficiency policy;
- source promotion decisions and external engineering corpus data.

## Current RAGS repository records

Existing reconstruction records:

- `README.md` — shared RAG ownership boundary.
- `docs/reconstruction/RAGS_RECONSTRUCTION_SCOPE_AND_DONOR_INVENTORY.md`
- `docs/reconstruction/RAGS_ENGINEERING_RAG_DONOR_CLASSIFICATION.md`
- this checkpoint.

No canonical implementation source has yet been promoted into RAGS.

## Donor lineages already established

### Historical R2 — `rag_project/cics/`

Strong existing generic candidates include:

- `scripts/create_embeddings.py` — real resumable SentenceTransformer/memmap embedding implementation;
- `scripts/load_chat_embeddings_to_qdrant.py` — demonstrated batched Qdrant loading;
- `scripts/query_chat_rag.py` — retrieval implementation, but incompatible with its loader and requiring consolidation;
- `scripts/chunk_chat_corpus.py` — primarily CICS/domain-specific chunking logic.

Rejected or non-core R2 material includes the naive coding chunker, machine-specific path config, runtime checkpoints, game/resource wrappers, and the rejected heuristic project-extraction pipeline.

The R2 source is already preserved in the CICS recovery donor snapshots and historical evidence.

### Historical R3 — `rag_project/cics_v2/`

Strong existing generic candidates include:

- `hashing.py` — BLAKE3 hashing primitives;
- `manifest_builder.py` — deterministic manifest construction;
- `determinism_verifier.py` — repeat-build byte comparison;
- `metadata_validator.py` — validation concept, though incomplete JSON Schema enforcement;
- `audit_report.py` — deterministic audit/report concept.

Engineering-specific taxonomy/configuration from R3 is not universal shared RAG behavior.

The R3 source is already preserved in the CICS recovery donor snapshots and historical evidence.

### Current Engineering RAG pilot

Local repository:

`/run/media/deck/blAIne-476GB-SAM/blAIne/repositories/engineering-rag-corpus/`

Local HEAD observed at checkpoint:

`a69f3f7 — Calibrate AzerothCore retrieval abstention`

It is clean and its implementation is preserved remotely on:

`origin/recovery/local-pre-reconciliation-20260823`

Recent preserved commits:

- `a69f3f7 Calibrate AzerothCore retrieval abstention`
- `32b7d0c Implement AzerothCore wiki chunking pilot`
- `bb6d691 Register official AzerothCore Wiki snapshot`

The Engineering RAG pilot contains both domain-specific AzerothCore logic and reusable generic RAG mechanics.

Reusable donor concepts/implementation include:

- BM25 lexical retrieval;
- cosine similarity;
- reciprocal-rank fusion;
- Ollama embedding calls/model verification;
- dense/lexical/hybrid retrieval evaluation;
- deterministic build validation;
- generic abstention/evidence-sufficiency mechanics.

The large AzerothCore scripts are **mixed donors** and must not be copied wholesale into RAGS.

### Transitional generic work currently in CICS

CICS currently contains generic-looking work promoted before the RAG ownership boundary was corrected, including:

- `src/cics/provenance/hashing.py`
- `src/cics/provenance/identity.py`
- `schemas/source_record_v1.json`
- `schemas/document_record_v1.json`
- `schemas/chunk_record_v1.json`
- `schemas/embedding_manifest_record_v1.json`
- `schemas/vector_payload_v1.json`

These are **transitional consolidation candidates**. Do not delete them from CICS until equivalent shared RAGS ownership is established and CICS has a stable dependency/interface.

CICS local repo was clean and synchronized when this boundary work concluded, at/after boundary commit:

`ade0490 — Define CICS as a consumer of shared RAG infrastructure`

## Large historical corpus/data boundary

Do not copy these wholesale into RAGS Git:

- historical `cics_v2` ~27.73 GB corpus tree;
- historical `rag_sources` ~4.07 GB tree;
- acquired third-party repositories;
- raw corpora;
- normalized/generated chunks;
- embedding matrices;
- Qdrant database state/WAL;
- checkpoints;
- model weights;
- virtual environments;
- logs/caches.

They are corpus/runtime/evidence, not canonical product source.

## Critical user correction

The work must remain **consolidation**, not architecture design.

Do not invent a new generic RAG architecture merely because the new canonical repository exists.

The required workflow is:

1. identify existing implementations;
2. preserve them;
3. identify duplicates and successor versions;
4. determine the strongest existing implementation for each generic RAG component;
5. consolidate those existing components into RAGS;
6. remove duplicate generic ownership from consumer projects only after the shared implementation is established;
7. only then identify any genuinely missing implementation.

## Exact next task on resume

Resume with an **existing-component inventory and winner/duplicate determination** across:

1. R2 generic RAG files;
2. R3 deterministic-control files;
3. reusable portions of Engineering RAG commit `a69f3f7`;
4. transitional generic CICS source/schemas.

For each existing component, determine:

- what it already does;
- whether an exact/near duplicate exists;
- whether a later recovered implementation supersedes it;
- whether it is generic RAG or domain-specific;
- whether to preserve as canonical, adapt during consolidation, reject as obsolete, or retain as historical/runtime only.

Then physically consolidate the selected **existing** generic RAG source into this repository under controlled commits.

Do **not** start by designing new interfaces, module trees, schemas, or features.

## Repository-state caution

Engineering RAG local `main` currently has no normal `origin/main` upstream association visible in `git branch -vv`; its preserved implementation is associated with the remote recovery branch above. Do not reset, rebase, delete, or overwrite that branch during consolidation.

No donor source should be deleted from CICS or Engineering RAG until the consolidated RAGS copy has been committed, tested, and ownership migration is explicitly verified.
