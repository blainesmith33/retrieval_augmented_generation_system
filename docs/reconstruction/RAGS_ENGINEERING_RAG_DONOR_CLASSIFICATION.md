# RAGS Engineering RAG Donor Classification

Status: reconstruction/consolidation evidence record  
Prepared: 2026-08-25

## 1. Source examined

Repository: `blainesmith33/engineering-rag-corpus`

Authoritative recovered implementation branch:

```text
recovery/local-pre-reconciliation-20260823
```

Recovered implementation tip:

```text
a69f3f70a10190ed19fb4952a799751e58c09b27
Calibrate AzerothCore retrieval abstention
```

The local `main` branch observed on the Steam Deck points to the same recovered implementation commit but does not currently track GitHub `main`. GitHub `main` contains only the later reconstruction README, while the implementation is preserved on the recovery branch.

This classification is read-only. It does not move, delete, rewrite, or merge Engineering RAG code.

## 2. High-level conclusion

The current Engineering RAG implementation is a **mixed domain pilot**.

It contains:

1. AzerothCore-specific source acquisition, parsing, normalization, chunking policy, evaluation data, and evidence interpretation that belong in `engineering-rag-corpus`;
2. generic RAG mechanics embedded inside the same scripts that belong conceptually in the shared Retrieval Augmented Generation System;
3. generic-looking schemas that are still coupled to Engineering RAG assumptions and therefore require adaptation rather than direct promotion.

The Engineering RAG repository must therefore remain a donor and consumer, not become the shared RAG core.

## 3. Repository inventory classification

### KEEP WITH ENGINEERING RAG

These are domain-specific assets and should remain owned by `engineering-rag-corpus`:

```text
config/azerothcore-wiki-abstention-evaluation.json
config/azerothcore-wiki-chunking-sample.json
config/azerothcore-wiki-evaluation-questions.json

docs/azerothcore-wiki-abstention.md
docs/azerothcore-wiki-normalization-chunking.md
docs/external-data-storage.md

reports/azerothcore-wiki-acquisition.md

sources/azerothcore_wiki_official/acquisition.json
sources/azerothcore_wiki_official/inclusion-exclusion-policy.json
sources/azerothcore_wiki_official/source.json
sources/registry.json

tests/test_azerothcore_wiki_abstention.py
tests/test_azerothcore_wiki_chunking.py
```

The tests remain valuable after shared-RAG extraction because they can become consumer/integration tests proving that Engineering RAG still works against the shared interfaces.

## 4. Mixed implementation donors

### `scripts/azerothcore_wiki_chunking.py`

Disposition: **ADAPT / SPLIT**

The file is not a generic module despite containing useful reusable logic.

#### Engineering-RAG-owned behavior

Keep conceptually in Engineering RAG:

- `PARSER_NAME = "azerothcore_wiki_markdown"`;
- AzerothCore source ID, pinned commit, provenance and authority constants;
- Markdown front-matter behavior specific to the AzerothCore Wiki;
- Liquid include resolution against the Wiki `_includes` tree;
- AzerothCore navigation/boilerplate removal rules;
- English/Spanish translation pairing behavior;
- redirect handling and Wiki URL construction;
- GM-command-table family handling;
- AzerothCore sample-size safety gate;
- Profile A/B/C decisions and the domain decision to reject fixed-token production chunking;
- manually selected pilot source paths;
- AzerothCore-specific retrieval evaluation questions and expected headings;
- pilot namespace naming and acceptance reporting.

#### Shared-RAG donor behavior

Extract concepts, not the whole implementation:

- canonical JSON serialization helper;
- content hashing and stable-ID concepts;
- generic tokenization interfaces;
- structural unit representation;
- generic Markdown structural parsing primitives where they can be parser-neutral;
- generic large-unit splitting interfaces;
- chunk adjacency metadata concepts;
- deterministic build validation pattern;
- generic JSON/JSONL read/write support;
- local embedding-provider interface;
- Ollama model-availability and model-metadata inspection concepts;
- batch embedding execution;
- cosine similarity;
- BM25 lexical retrieval;
- deterministic score ordering;
- reciprocal-rank fusion (RRF);
- dense/lexical/hybrid retrieval orchestration concepts;
- retrieval metrics such as Recall@K and MRR;
- embedding dimension/count validation;
- duplicate-content-rate reporting;
- temporary evaluation namespace/build concepts.

#### Reasons direct promotion is rejected

The file currently combines all layers in one script and includes:

- source-specific constants;
- model-specific constants;
- hard-coded evaluation behavior;
- SHA-256 identity conventions that conflict with the newer portable identity contract being reconstructed from CICS/R3 evidence;
- absolute source paths in generated document/chunk records;
- array-position-based retrieval internals;
- pilot-specific namespaces and thresholds;
- parser, chunker, embedder, retriever, evaluator, validator, and report generator in one module.

Therefore it is a strong behavioral donor but a poor canonical source-file donor.

## 5. Abstention/evidence-sufficiency donor

### `scripts/azerothcore_wiki_abstention.py`

Disposition: **ADAPT / SPLIT**

#### Engineering-RAG-owned behavior

Remain in Engineering RAG:

- AzerothCore-specific confidence component/version IDs;
- pilot model/digest/dimension constants;
- reference-page selection;
- English/Spanish marker vocabulary;
- command/config/path identifier heuristics tuned to engineering documentation;
- engineering relation-term vocabulary;
- specific expected source/heading/support labels;
- pilot-specific thresholds and holdout structure;
- engineering evidence-completeness interpretation.

#### Shared-RAG donor behavior

Potential generic extraction targets:

- decision vocabulary pattern: `supported`, `insufficient_evidence`, `no_relevant_evidence`;
- calibration/locked-holdout separation;
- generic evidence-score aggregation interfaces;
- normalized score-margin calculation;
- token-coverage primitives;
- percentile/calibration helpers;
- structural-completeness hooks;
- retrieved-neighbor expansion interfaces;
- false-evidence acceptance and rejection metrics;
- evidence-sufficiency evaluation framework;
- abstention decision interface that returns evidence state independently of answer generation.

The shared RAG system should provide framework primitives and scoring contracts. Engineering RAG should supply the domain features, identifiers, thresholds, and evaluation sets.

## 6. Schema donors

### `schemas/source-record.schema.json`

Disposition: **ADAPT**

Useful concepts:

- explicit source ID/name;
- provenance and authority;
- upstream project/remote/revision;
- acquisition date/license;
- file/byte counts;
- inventory hash;
- parser/chunking-profile declarations;
- source/inclusion status.

Must not be promoted directly because it currently:

- identifies itself as an Engineering RAG schema;
- permits arbitrary additional properties;
- requires an absolute `local_snapshot_path`;
- encodes Engineering RAG provenance classes directly in the generic record;
- assumes Git source revision fields for every source;
- uses SHA-256-specific inventory hash syntax;
- mixes portable source identity with deployment placement.

The shared RAG source schema should separate portable source registration from deployment/runtime locators and allow consumer-defined authority/taxonomy extensions through controlled policy.

### `schemas/acquisition-manifest.schema.json`

Disposition: **ADAPT**

Useful concepts:

- acquisition method;
- resolved upstream revision;
- inventory summary;
- Git validation result;
- license and safety records.

Must not be promoted directly because it:

- requires `git_clone_full` as the acquisition method;
- requires an absolute snapshot path;
- is Engineering-RAG-namespaced;
- permits unrestricted additional properties;
- is tied specifically to Git acquisition rather than a generic source-acquisition contract.

This is best reconstructed as a generic acquisition-receipt interface with provider/source-type extensions.

## 7. Generic components demonstrated by the pilot

The Engineering RAG implementation provides direct historical proof that the following generic capabilities were already built and exercised in some form:

- deterministic normalization output;
- structural chunking;
- table-aware chunk splitting;
- code-with-context preservation;
- fixed-window baseline comparison;
- batch local embeddings through Ollama;
- dense cosine retrieval;
- BM25 lexical retrieval;
- hybrid retrieval through RRF;
- Recall@K/MRR evaluation;
- exact-identifier retrieval evaluation;
- unsupported-question abstention;
- locked-holdout calibration discipline;
- evidence sufficiency classification;
- source/chunk/embedding count and dimension validation;
- deterministic second-run comparison;
- separation of frozen source data and generated experiment state from Git.

These capabilities should be reconciled with older R2/R3 RAG donors before any fresh shared implementation is written.

## 8. Boundary after extraction

Target architecture:

```text
engineering-rag-corpus
    |
    | owns AzerothCore/engineering semantics,
    | parsers, profiles, policies, evaluations
    v
retrieval_augmented_generation_system
    |
    | owns generic manifests, embedding providers,
    | dense/lexical/hybrid retrieval, validation,
    | evaluation framework, build identities
    v
runtime stores / models / indexes
```

Engineering RAG may implement adapters conforming to shared parser/chunker interfaces, but the generic engine must not contain AzerothCore-specific constants or source semantics.

## 9. No-migration rule yet

No Engineering RAG code should be deleted or moved yet.

Before extraction, shared RAG reconstruction must also compare:

- recovered R2 embedding and Qdrant implementations;
- recovered R3 deterministic hashing/manifest/control tooling;
- transitional generic contracts currently reconstructed in CICS;
- the Engineering RAG pilot classified here.

Only after cross-donor comparison should one canonical implementation be promoted.

## 10. Next reconstruction gate

Create a shared component consolidation matrix covering at least:

1. source registration/acquisition;
2. portable identity and hashing;
3. manifests and schemas;
4. normalization interfaces;
5. chunking framework;
6. embedding providers/builds;
7. lexical retrieval;
8. dense retrieval;
9. hybrid ranking;
10. vector-store adapters/Qdrant;
11. validation/determinism;
12. evaluation and abstention.

Each donor implementation should then be classified KEEP, ADAPT, REJECT, DOMAIN-SPECIFIC, or RUNTIME/HISTORICAL before shared source promotion begins.
