from pathlib import Path
from langchain_core.documents import Document
from langchain_community.vectorstores import FAISS
import faiss
from rag.embeddings import get_embeddings
from memory.database import insert_conversation
from langchain_community.docstore.in_memory import InMemoryDocstore


VECTOR_PATH = "faiss_db/memory"


def load_memory_db():

    embeddings = get_embeddings()

    if Path(VECTOR_PATH).exists():

        return FAISS.load_local(
            VECTOR_PATH,
            embeddings,
            allow_dangerous_deserialization=True,
        )

    return FAISS.from_documents([], embeddings)


def initialize_memory_store():

    if Path(VECTOR_PATH).exists():
        return

    embeddings = get_embeddings()

    dimension = len(
        embeddings.embed_query("test")
    )

    index = faiss.IndexFlatL2(dimension)

    db = FAISS(
        embedding_function=embeddings,
        index=index,
        docstore=InMemoryDocstore(),
        index_to_docstore_id={}
    )

    db.save_local(VECTOR_PATH)

    print("Memory FAISS initialized.")

def store_memory(user_msg, assistant_msg, summary):

    conversation_id = insert_conversation(
        user_msg,
        assistant_msg,
    )

    memory_db = load_memory_db()

    doc = Document(

        page_content=f"""
Summary:
{summary}

Customer:
{user_msg}

Assistant:
{assistant_msg}
""",

        metadata={
            "conversation_id": conversation_id
        },
    )

    memory_db.add_documents([doc])

    memory_db.save_local(VECTOR_PATH)

    return conversation_id