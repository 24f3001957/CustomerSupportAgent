def agent_router(state):
    """
    Routes the query to the appropriate specialist agent.
    """
    return state["query_category"].lower()


def approval_router(state):
    """
    Determines whether the workflow should pause for
    human approval or continue directly to the supervisor.
    """

    if state.get("requires_approval", False):
        return "approval"

    return "supervisor"