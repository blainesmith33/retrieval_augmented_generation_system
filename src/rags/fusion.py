"""Shared rank fusion using the same Qdrant helper as the pilot."""
def hybrid(keyword_hits, dense_hits, limit=80):
    from qdrant_client import models
    from qdrant_client.hybrid.fusion import reciprocal_rank_fusion
    from uuid import NAMESPACE_URL, uuid5
    if limit < 1:
        raise ValueError("limit must be positive")
    legs = [[models.ScoredPoint(id=str(uuid5(NAMESPACE_URL, key)), version=0,
                               score=float(score), payload={"chunk_id": key})
             for key, score in hits] for hits in (keyword_hits, dense_hits)]
    return [(p.payload["chunk_id"], p.score) for p in reciprocal_rank_fusion(legs, limit=limit)]
