import numpy as np

memory_index = []
memory_chunks = []

def save_memory(question, answer, embedding):

    memory_index.append(embedding)

    memory_chunks.append({
        "question": question,
        "answer": answer
    })


def search_memory(query_embedding, k=2):

    if len(memory_index) == 0:
        return []

    distances = []

    for emb in memory_index:
        dist = np.linalg.norm(query_embedding - emb)
        distances.append(dist)

    indices = np.argsort(distances)[:k]

    return [memory_chunks[i] for i in indices]