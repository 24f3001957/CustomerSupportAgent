from langchain_core.messages import AIMessage
from llm.llm import llm


def sales_agent(state):

    prompt = f"""
You are the Sales Support Agent for ABC Technologies.

Answer ONLY sales related questions.

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Customer Question:
{state["query"]}

Instructions:

- Be professional.
- Be concise.
- Use only the provided context.
- Never make up information.
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }