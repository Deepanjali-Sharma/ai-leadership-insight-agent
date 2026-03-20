from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from text_loader import load_documents

def create_vector_store(documents):
    print("Documents received in embedding function:", len(documents))

    embeddings = HuggingFaceEmbeddings(
        model_name="all-MiniLM-L6-v2"
    )

    db = FAISS.from_documents(documents, embeddings)

    db.save_local("vector_db")

    print("\nVector store created!")
    print("Documents in docstore:", len(db.index_to_docstore_id))
    print("Total vectors in FAISS index:", db.index.ntotal)
    print("Vector DB saved to 'vector_db/' folder")
    
    return db