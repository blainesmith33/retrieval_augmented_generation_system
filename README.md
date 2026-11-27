# Retrieval Augmented Generation System

This repository defines the intended home for reusable RAG infrastructure shared by projects such as CICS and Engineering RAG Corpus. Its current state is **architecture and repository reconstruction documentation**. The checkout contains a README and three reconstruction documents; it does not contain the shared RAG engine, adapters, or test suite described as future ownership.

## Purpose and boundary

The project is intended to own generic source and corpus manifests, normalization interfaces, chunking and embedding machinery, vector-store adapters, retrieval contracts, integrity checks, build receipts, and evaluation infrastructure. Consuming projects should own the meaning of their domain data, source-specific policy, and interpretation of retrieval results.

- **CICS** owns conversation semantics, roles/timestamps, continuity, project identity, and governed artifact behavior.
- **Engineering RAG Corpus** owns engineering-source registration, source authority, domain-specific normalization and chunking policy, and evaluation material.
- This repository is intended to own reusable retrieval mechanics. The ownership boundary is documented; the implementation has not yet been consolidated here.

## Current repository contents

- `README.md` — intended scope and ownership boundaries.
- `docs/reconstruction/` — donor lineage, scope, and reconstruction notes for the CICS and Engineering RAG work.

There is no current implementation code or automated test suite in this checkout. Historical code and runtime data mentioned in reconstruction documents are evidence and potential donors, not executable capabilities of this repository.

## Development context

The shared boundary emerged while reconciling retrieval work that had accumulated inside CICS and Engineering RAG. The architecture decision is explicit that historical filesystem location does not determine final ownership, and that generic retrieval components should not be copied wholesale into CICS. This is a repository-boundary decision, not evidence that migration or integration has already happened. [See `docs/reconstruction/CICS_RAG_BOUNDARY_DECISION.md` and `docs/reconstruction/CICS_PROJECT_RECONSTRUCTION.md`.]

The broader direction is human-led and AI-assisted: project objectives and ownership constraints are established and reviewed by Blaine; AI tools have contributed technical analysis, documentation, and implementation assistance across source projects. This repository itself currently demonstrates the architecture decision, not a completed RAG product.

## Relationship and current status

```text
CICS ------------------+
                       +--> intended shared RAG capability
Engineering RAG -------+
```

This is a target dependency relationship. No consumer integration is present in this repository. Corpus files, embeddings, vector database state, model weights, caches, and checkpoints are intended to remain external runtime data with portable provenance and build records.

## Next work

Before implementation is claimed, the donor repositories and lineages need a component-level inventory, ownership decisions, migration, stable interfaces, reproducible builds, and tests. Until then, describe this project as **documented architecture/reconstruction work; implementation not yet present here**.

## References

- [`docs/reconstruction/CICS_RAG_BOUNDARY_DECISION.md`](docs/reconstruction/CICS_RAG_BOUNDARY_DECISION.md)
- [`docs/reconstruction/CICS_PROJECT_RECONSTRUCTION.md`](docs/reconstruction/CICS_PROJECT_RECONSTRUCTION.md)
- [`docs/reconstruction/CICS_EVIDENCE_INDEX.md`](docs/reconstruction/CICS_EVIDENCE_INDEX.md)
