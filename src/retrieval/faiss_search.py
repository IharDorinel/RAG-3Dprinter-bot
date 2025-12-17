import numpy as np

def faiss_search(query, chunks, index, embedder, top_k=5):
    q_emb = embedder.encode([query], normalize_embeddings=True).astype("float32")
    scores, indices = index.search(q_emb, top_k)
    return [chunks[i] for i in indices[0]]