from memory.summarizer import summarize_interaction
from memory.memory_store import store_memory
from memory.memory_retriever import retrieve_memories


def save_memory(user_msg, assistant_msg):

    summary = summarize_interaction(
        user_msg,
        assistant_msg,
    )

    return store_memory(
        user_msg,
        assistant_msg,
        summary,
    )


def get_memory(query, k=4):

    return retrieve_memories(
        query,
        k=k,
    )