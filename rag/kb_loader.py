from langchain_community.document_loaders import TextLoader
from rag.config import KB_PATH

def load_kb_documents():
    docs = []

    for file in KB_PATH.glob("*.txt"):
        loader = TextLoader(str(file), encoding="utf-8")
        docs.extend(loader.load())

    return docs