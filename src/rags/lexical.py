"""SQLite FTS5 retrieval, extracted from the CICS pilot."""
import re
import sqlite3

STOP_WORDS = set("""a an and are as at be been but by can could did do does doing for from get got had has have
how i if in into is it its me my of on or out own s so still supposed than that the their them
there these they this to up us was were what when where which who why will with would you your""".split())

def build_index(records):
    """Build an in-memory index from (identifier, content) pairs."""
    connection = sqlite3.connect(":memory:")
    try:
        connection.execute("CREATE VIRTUAL TABLE chunks USING fts5(row_id UNINDEXED, content)")
        connection.executemany("INSERT INTO chunks(row_id, content) VALUES (?, ?)", records)
        connection.commit()
        return connection
    except BaseException:
        connection.close()
        raise

def lexical(connection, query, depth=80):
    if depth < 1:
        raise ValueError("depth must be positive")
    terms = dict.fromkeys(re.findall(r"\w+", query.lower()))
    match = " OR ".join(f'"{word}"' for word in terms if len(word) > 1 and word not in STOP_WORDS)
    if not match:
        return []
    return connection.execute(
        "SELECT row_id, bm25(chunks) FROM chunks WHERE chunks MATCH ? ORDER BY bm25(chunks), rowid LIMIT ?",
        (match, depth),
    ).fetchall()
