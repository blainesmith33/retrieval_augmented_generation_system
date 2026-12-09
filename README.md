# Retrieval Augmented Generation System

Reusable retrieval infrastructure for CICS and Engineering RAG Corpus. The initial Python runtime has been extracted from the validated CICS personal-chat pilot; consumer integration and equivalence testing are pending.

## Runtime

- `src/rags/embedding.py`: BGE windowed CLS embedding with normalized float32 output.
- `src/rags/lexical.py`: SQLite FTS5 keyword search.
- `src/rags/vector_store.py`: persistent local Qdrant build, reopen verification and exact dense retrieval.
- `src/rags/fusion.py`: reciprocal rank fusion via Qdrant Client.
- `tests/`: synthetic lexical and vector round-trip tests.

Install and test in an isolated Python environment:

```bash
python -m pip install -e '.[embedding]'
python -m unittest discover -s tests -v
```

Model files are supplied externally; the embedding function accepts a configured ONNX session and tokenizer. The runtime does not download models or contain personal corpus data.

## Ownership

RAGS owns generic embedding, indexing, retrieval, integrity and evaluation infrastructure. CICS owns conversation semantics, provenance, section/language policy and conversational context reconstruction. Engineering RAG Corpus owns engineering source interpretation and domain policy. Corpus data, model weights, embeddings and vector state remain external.

## Status

Initial runtime extraction only. The donor CICS pilot passed 311 tests, but shared-package tests and byte-equivalence replay have not yet been executed. Evidence sufficiency, consumer integration and full-scale validation remain pending. See [PROJECT_STATUS.md](PROJECT_STATUS.md).

## Reconstruction records

- [Scope and donor inventory](docs/reconstruction/RAGS_RECONSTRUCTION_SCOPE_AND_DONOR_INVENTORY.md)
- [Engineering RAG donor classification](docs/reconstruction/RAGS_ENGINEERING_RAG_DONOR_CLASSIFICATION.md)
- [Session checkpoint](docs/reconstruction/RAGS_SESSION_CHECKPOINT_2026-08-25.md)
