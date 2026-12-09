"""Persistent local Qdrant indexing and verification."""
from pathlib import Path
from uuid import NAMESPACE_URL, uuid5
import numpy as np

def build_verified_index(location, collection, vectors, payloads):
    from qdrant_client import QdrantClient, models
    location = Path(location)
    if location.exists():
        raise FileExistsError(location)
    if vectors.ndim != 2 or not len(payloads) or len(vectors) != len(payloads):
        raise ValueError("Invalid vector/payload shape")
    if not np.isfinite(vectors).all() or not np.allclose(np.linalg.norm(vectors, axis=1), 1):
        raise ValueError("Expected finite normalized vectors")
    ids = [str(uuid5(NAMESPACE_URL, row["chunk_id"])) for row in payloads]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate chunk IDs")
    store = QdrantClient(path=str(location))
    try:
        store.create_collection(collection, vectors_config=models.VectorParams(
            size=vectors.shape[1], distance=models.Distance.COSINE))
        for offset in range(0, len(payloads), 256):
            store.upsert(collection, points=[
                models.PointStruct(id=ids[i], vector=vectors[i].tolist(), payload=payloads[i])
                for i in range(offset, min(offset+256, len(payloads)))
            ], wait=True)
    finally:
        store.close()
    store = QdrantClient(path=str(location))
    try:
        if store.count(collection, exact=True).count != len(payloads):
            raise ValueError("Point count mismatch")
        for offset in range(0, len(ids), 256):
            points = store.retrieve(collection, ids=ids[offset:offset+256], with_payload=True, with_vectors=True)
            restored = {str(p.id): p for p in points}
            for i in range(offset, min(offset+256, len(ids))):
                point = restored[ids[i]]
                if point.payload != payloads[i] or not np.allclose(point.vector, vectors[i], atol=2e-6):
                    raise ValueError("Point verification failed")
        return store
    except BaseException:
        store.close()
        raise

def dense(store, collection, query, depth=80):
    from qdrant_client import models
    if depth < 1:
        raise ValueError("depth must be positive")
    points = store.query_points(collection, query=query.tolist(), limit=depth,
                                search_params=models.SearchParams(exact=True)).points
    return [(p.payload["chunk_id"], p.score) for p in points]
