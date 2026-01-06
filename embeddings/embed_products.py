import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from db.database import get_connection
import os

os.makedirs("data", exist_ok=True)

# Load FREE local model
model = SentenceTransformer("all-MiniLM-L6-v2")

conn = get_connection()
rows = conn.execute("SELECT id, name FROM products").fetchall()
conn.close()

texts = []
ids = []

for pid, name in rows:
    texts.append(name)
    ids.append(pid)

# Generate embeddings
embeddings = model.encode(texts)
embeddings = np.array(embeddings).astype("float32")

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(embeddings)

# Save index + ID mapping
faiss.write_index(index, "data/faiss.index")
np.save("data/product_ids.npy", np.array(ids))

print("FAISS index created successfully (FREE embeddings)")
