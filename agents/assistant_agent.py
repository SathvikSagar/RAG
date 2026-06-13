from vector_store.faiss_store import search
from memory.vector_memory import search_memory
from processing.embeddings import get_embedding
from llm.answer_generator import generate_answer


def run_agent(question):

    q_embedding = get_embedding(question)

    # Search documents
    doc_results = search(q_embedding)

    # Search semantic memory
    memory_results = search_memory(q_embedding)

    context = ""

    if doc_results:
        for r in doc_results:
            context += r + "\n"

    if memory_results:
        for m in memory_results:
            context += m["answer"] + "\n"

    # Generate final AI answer
    answer = generate_answer(question, context)

    return answer