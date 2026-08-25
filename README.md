# Retrieval Augmented Generation System

A shared, reusable RAG platform for source ingestion, normalization, chunking, embeddings, indexing, retrieval, evaluation, provenance, and deterministic corpus management across multiple AI systems and domain-specific knowledge projects.

## Purpose

This repository is the canonical home for **generic Retrieval-Augmented Generation infrastructure** used across blAIne projects.

It exists to prevent each consuming project from independently implementing its own chunking, embedding, indexing, retrieval, validation, and corpus-build machinery.

The system owns **how RAG works**. Consumer projects own **what their information means and how their domain uses retrieval**.

## Core ownership

This repository is intended to own reusable capabilities including:

- source registration and portable provenance;
- source/document/chunk manifests;
- deterministic hashing and build identity;
- normalization interfaces and parser contracts;
- generic chunking framework and chunk records;
- embedding generation and embedding manifests;
- vector-store interfaces and adapters;
- Qdrant integration;
- lexical retrieval;
- dense retrieval;
- hybrid retrieval and ranking;
- shared retrieval-result contracts;
- corpus validation and integrity checks;
- deterministic rebuild verification;
- evaluation and regression infrastructure;
- evidence-sufficiency and abstention primitives where they are domain-neutral;
- portable build receipts and runtime/source separation;
- APIs/interfaces used by RAG-consuming systems.

## Consumer boundaries

### CICS

`chat_intelligence_and_continuity_system` consumes RAG capabilities but does not own their generic implementation.

CICS retains ownership of:

- ChatGPT/conversation parsing semantics;
- normalized conversation/message meaning;
- conversation provenance and continuity;
- decisions, reversals, contradictions, tasks, and timelines;
- project/entity continuity derived from governed evidence;
- CICS-specific retrieval policy and result interpretation;
- artifact governance and continuity behavior.

Generic embedding, indexing, vector-store, retrieval-engine, and corpus-build machinery belongs here instead.

### Engineering RAG Corpus

`engineering-rag-corpus` is a domain-specific consumer and corpus project.

It retains ownership of:

- engineering source registries;
- engineering provenance and authority policy;
- engineering-specific normalizers/parsers;
- source-aware engineering chunking profiles;
- engineering evaluation questions and holdouts;
- engineering-specific evidence-sufficiency rules;
- domain taxonomies and source promotion decisions;
- the external engineering corpus and generated data.

Generic embedding, indexing, retrieval, vector-store, manifest, and build infrastructure should migrate to or depend on this shared RAG system where practical.

## Historical reconstruction

This repository is not being designed from scratch without regard to prior work.

Known historical donor lineages include generic RAG/corpus infrastructure recovered from:

- historical `rag_project/cics/` tooling;
- historical `rag_project/cics_v2/` deterministic corpus-control tooling;
- historical `cics_v2/` and `rag_sources/` corpus work where it represents reusable RAG behavior rather than corpus data;
- transitional generic RAG contracts recently reconstructed inside CICS;
- generic infrastructure currently mixed into `engineering-rag-corpus`.

Those sources are **donors**, not repositories to copy wholesale. Domain-specific CICS or Engineering RAG behavior must remain with its owning project.

## Data boundary

Large or mutable data does not belong in normal Git history.

Examples that remain external/runtime data include:

- raw source corpora;
- acquired third-party repositories;
- normalized document stores;
- generated chunk payloads;
- embedding matrices;
- vector-database files and WAL/state;
- model weights;
- mutable checkpoints;
- caches, logs, and virtual environments.

Git should contain the reusable source code, schemas, portable configuration, tests, compact manifests/registries, evaluation definitions, architecture decisions, and reproducibility metadata necessary to rebuild and validate those external assets.

## Reconstruction rule

Before implementing new generic RAG functionality, recovered RAG lineages must be inventoried and classified component-by-component as reusable, adaptable, domain-specific, obsolete, generated/runtime-only, or historical evidence.

The immediate task is therefore **RAG repository reconstruction and consolidation**, not a greenfield rewrite.
