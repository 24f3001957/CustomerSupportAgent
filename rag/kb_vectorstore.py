from langchain_community.vectorstores import FAISS
from rag.embeddings import get_embeddings
from rag.splitter import get_splitter
from rag.kb_loader import load_kb_documents


def build_kb_index():
    docs = load_kb_documents()
    print(f"Loaded {len(docs)} documents")

    splitter = get_splitter()
    chunks = splitter.split_documents(docs)
    print(f"Created {len(chunks)} chunks")

    embeddings = get_embeddings()

    db = FAISS.from_documents(chunks, embeddings)
    db.save_local("faiss_db/kb")

    print("Knowledge Base index created successfully!")

    return db


if __name__ == "__main__":
    build_kb_index()