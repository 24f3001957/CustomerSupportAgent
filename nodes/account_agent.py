from langchain_core.messages import AIMessage
from llm.llm import llm


def account_agent(state):

    prompt = f"""
You are the Account Support Agent.

Help with:

- Login
- Password Reset
- Profile Updates
- Account Settings

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Customer Question:
{state["query"]}

Instructions:
- Use only the supplied context.
- Be friendly.
- Never invent information.
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }