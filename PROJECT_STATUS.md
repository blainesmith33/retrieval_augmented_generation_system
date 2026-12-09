# PROJECT_STATUS — retrieval_augmented_generation_system

Updated 2026-12-08.

## Current checkpoint

Initial executable shared runtime extracted from the CICS 50-conversation pilot at CICS commit `663a1ef`. Modules in `src/rags` provide BGE windowed embedding, SQLite FTS5 retrieval, persistent local Qdrant indexing and verification, exact dense search and reciprocal rank fusion. Package configuration and synthetic lexical/vector tests are tracked. Private questions, manifests, model weights and corpus data are excluded.

## Verification and remaining work

The donor pilot passed 311 CICS tests and deterministic replay. The extracted shared package has not yet been executed against the donor artifacts; equivalence is not established. Next run synthetic tests, compare shared outputs against sealed pilot outputs, integrate the CICS adapter without changing source semantics, then evaluate evidence sufficiency on fresh supported and unsupported questions. Full corpus processing remains pending. The historical reconstruction documents remain authoritative for ownership boundaries.
