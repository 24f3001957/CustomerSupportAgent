from rag.kb_retriever import retrieve_kb


def kb_node(state):

    query = state["messages"][-1].content

    kb_context = retrieve_kb(query)

    return {
        **state,
        "kb_context": kb_context
    }