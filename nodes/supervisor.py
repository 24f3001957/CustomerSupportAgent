from langchain_core.messages import AIMessage
from llm.llm import llm


def supervisor(state):

    question = state["messages"][-1].content

    # -------------------------
    # General Query
    # -------------------------

    if not state.get("response"):

        prompt = f"""
You are the Customer Support Supervisor.

Answer the customer's question using the provided context.

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Customer Question:
{question}

Instructions:

- Be professional.
- Use only the provided context.
- Do not hallucinate.
- If the answer isn't available, politely say so.
"""

    # -------------------------
    # Review Agent Response
    # -------------------------

    else:

        prompt = f"""
You are the Customer Support Supervisor.

Review and improve the draft response.

Customer Question:
{question}

Draft Response:
{state["response"]}

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Instructions:

- Correct mistakes.
- Improve clarity.
- Improve grammar.
- Keep the tone professional.
- Do not add information not present in the provided context.

Return only the improved response.
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "response": result.content,
        "messages": [AIMessage(content=result.content)]
    }