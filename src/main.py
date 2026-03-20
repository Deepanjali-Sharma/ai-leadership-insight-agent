from text_loader import load_documents
from embedding import create_vector_store
from retriever import get_retriever
from generate import generate_answer
import os
import time


def run_pipeline():
    print("RUN PIPELINE STARTED")
    docs = load_documents()

    if not os.path.exists("vector_db"):
        print("Creating vector database...")
        create_vector_store(docs)
        time.sleep(2)
    else:
        print("Vector DB already exists. Skipping embedding step.")

    retriever = get_retriever()

    while True:
        query = input("\nAsk a question (or type 'exit'): ")

        if query.lower() == "exit":
            break

        retrieved_docs = retriever.invoke(query)
        answer = generate_answer(query, retrieved_docs)

        print("\nAnswer:\n", answer)

if __name__ == "__main__":
    run_pipeline()