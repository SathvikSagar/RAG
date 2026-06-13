from processing.document_processor import process_documents
from agents.assistant_agent import run_agent
from processing.embeddings import get_embedding
from memory.vector_memory import save_memory

# Load documents
process_documents("data")

while True:

    question = input("\nAsk a question: ")

    answer = run_agent(question)

    print("\nAI Answer:\n")
    print(answer)

    embedding = get_embedding(question)

    save_memory(question, answer, embedding)