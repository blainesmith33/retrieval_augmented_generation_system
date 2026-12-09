import tempfile
import unittest
from pathlib import Path
import numpy as np
from rags.vector_store import build_verified_index, dense
from rags.fusion import hybrid

class VectorTests(unittest.TestCase):
    def test_roundtrip(self):
        with tempfile.TemporaryDirectory() as root:
            vectors = np.eye(2, dtype=np.float32)
            store = build_verified_index(Path(root)/"index", "synthetic", vectors,
                                         [{"chunk_id":"a"}, {"chunk_id":"b"}])
            try:
                hits = dense(store, "synthetic", vectors[0])
                self.assertEqual(hits[0][0], "a")
                self.assertEqual(hybrid([("a", -1.0)], hits)[0][0], "a")
            finally:
                store.close()
