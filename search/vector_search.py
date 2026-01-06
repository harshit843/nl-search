import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from db.database import get_connection

# Load model & index
model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.read_index("data/faiss.index")
product_ids = np.load("data/product_ids.npy")

def vector_search(query, k=3):
    query_embedding = model.encode([query]).astype("float32")
    distances, indices = index.search(query_embedding, k)

    conn = get_connection()
    results = []

    for idx in indices[0]:
        pid = int(product_ids[idx])
        row = conn.execute(
            "SELECT name, price FROM products WHERE id=?",
            (pid,)
        ).fetchone()
        if row:
            results.append(row)

    conn.close()
    return results
