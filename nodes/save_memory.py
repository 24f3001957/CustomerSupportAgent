from memory.memory_pipeline import save_memory as pipeline_save_memory


def save_memory(state):

    pipeline_save_memory(
        state["query"],
        state["response"],
    )

    return state