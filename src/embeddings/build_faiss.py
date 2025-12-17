import faiss
import numpy as np

def build_faiss_index(chunks, embedder):
    texts = [c["content_chunk"] for c in chunks]
    embeddings = embedder.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        normalize_embeddings=True
    ).astype("float32")

    index = faiss.IndexFlatIP(embeddings.shape[1])
    index.add(embeddings)

    faiss.write_index("data/indexes/3dtoday.index", index)
    np.save("data/indexes/3dtoday_embeddings.npy", embeddings)
    return index, embeddings