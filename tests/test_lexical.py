import unittest
from rags.lexical import build_index, lexical

class LexicalTests(unittest.TestCase):
    def test_search(self):
        db = build_index([("a", "python implementation"), ("b", "unrelated")])
        try:
            self.assertEqual([row[0] for row in lexical(db, "the python")], ["a"])
            self.assertEqual(lexical(db, "the and"), [])
            self.assertEqual(lexical(db, 'python" OR *')[0][0], "a")
            with self.assertRaises(ValueError):
                lexical(db, "python", 0)
        finally:
            db.close()
