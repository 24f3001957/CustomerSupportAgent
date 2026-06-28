from langchain_community.vectorstores import FAISS

from rag.embeddings import get_embeddings
from memory.database import get_conversation


VECTOR_PATH = "faiss_db/memory"


def retrieve_memories(query, k=4):

    embeddings = get_embeddings()

    db = FAISS.load_local(
        VECTOR_PATH,
        embeddings,
        allow_dangerous_deserialization=True,
    )

    docs = db.similarity_search(query, k=k)

    conversations = []

    for doc in docs:

        conversation_id = doc.metadata["conversation_id"]

        row = get_conversation(conversation_id)

        if row:
            conversations.append(row)

    return conversations