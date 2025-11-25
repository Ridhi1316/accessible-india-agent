import sqlite3
import numpy as np
from sentence_transformers import SentenceTransformer
from typing import List, Tuple

class MemoryBank:
    def __init__(self, db_path: str = 'memory_bank.db'):
        self.db_path = db_path
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self._init_db()

    def _init_db(self):
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('''
            CREATE TABLE IF NOT EXISTS memory (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                text TEXT,
                embedding BLOB
            )
        ''')
        conn.commit()
        conn.close()

    def add_memory(self, user_id: str, text: str):
        emb = self.model.encode([text])[0].astype(np.float32).tobytes()
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('INSERT INTO memory (user_id, text, embedding) VALUES (?, ?, ?)', (user_id, text, emb))
        conn.commit()
        conn.close()

    def search(self, user_id: str, query: str, top_k: int = 5) -> List[Tuple[str, float]]:
        query_emb = self.model.encode([query])[0]
        conn = sqlite3.connect(self.db_path)
        c = conn.cursor()
        c.execute('SELECT text, embedding FROM memory WHERE user_id=?', (user_id,))
        rows = c.fetchall()
        conn.close()

        scored = []
        for text, emb_blob in rows:
            emb = np.frombuffer(emb_blob, dtype=np.float32)
            score = float(np.dot(query_emb, emb) /
                          (np.linalg.norm(query_emb) * np.linalg.norm(emb) + 1e-10))
            scored.append((text, score))
        scored.sort(key=lambda x: x[1], reverse=True)
        return scored[:top_k]
