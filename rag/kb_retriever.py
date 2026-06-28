from langchain_community.vectorstores import FAISS

from rag.embeddings import get_embeddings


VECTOR_PATH = "faiss_db/kb"


def retrieve_kb(query: str, k: int = 4):

    embeddings = get_embeddings()

    db = FAISS.load_local(
        VECTOR_PATH,
        embeddings,
        allow_dangerous_deserialization=True,
    )

    docs = db.similarity_search(query, k=k)

    context = "\n\n".join(
        doc.page_content
        for doc in docs
    )

    return context