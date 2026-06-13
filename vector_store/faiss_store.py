import faiss
import numpy as np

index = None
chunks_store = []

def create_index(embeddings, chunks):

    global index, chunks_store

    if len(embeddings) == 0:
        raise ValueError("No embeddings provided")

    dimension = len(embeddings[0])

    index = faiss.IndexFlatIP(dimension)

    embeddings_np = np.array(embeddings).astype("float32")

    index.add(embeddings_np)

    chunks_store = chunks


def search(query_embedding, k=5):

    global index, chunks_store

    if index is None:
        raise ValueError("Index not initialized. Call create_index() first.")

    query = np.array([query_embedding]).astype("float32")

    distances, indices = index.search(query, k)

    results = []

    for i in indices[0]:
        if i != -1:
            results.append(chunks_store[i])

    return results