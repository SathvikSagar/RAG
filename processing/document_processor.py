import os
from loaders.pdf_loader import load_pdf
from processing.chunking import split_text
from processing.embeddings import get_embedding
from vector_store.faiss_store import create_index


def process_documents(folder):

    all_chunks = []
    all_embeddings = []

    for file in os.listdir(folder):

        if file.endswith(".pdf"):

            path = os.path.join(folder, file)

            text = load_pdf(path)

            chunks = split_text(text)

            for chunk in chunks:
                emb = get_embedding(chunk)

                all_chunks.append(chunk)
                all_embeddings.append(emb)

    create_index(all_embeddings, all_chunks)

    print("All documents processed successfully")