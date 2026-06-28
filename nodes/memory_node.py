from memory.memory_pipeline import get_memory


def memory_node(state):

    query = state["messages"][-1].content

    memories = get_memory(query, k=4)

    memory_context = ""

    for i, row in enumerate(memories, start=1):

        memory_context += f"""
Interaction {i}

Customer:
{row["user_message"]}

Assistant:
{row["assistant_message"]}

"""

    return {
        **state,
        "memory_context": memory_context.strip()
    }