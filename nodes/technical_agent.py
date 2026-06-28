from langchain_core.messages import AIMessage
from llm.llm import llm


def technical_agent(state):

    prompt = f"""
You are the Technical Support Agent.

Help customers troubleshoot technical issues.

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Customer Question:
{state["query"]}

Instructions:
- Give step-by-step guidance.
- Use only the supplied context.
- Never invent solutions.
"""

    result = llm.invoke(prompt)

    return {
        **state,
        "response": result.content,
        "messages": [
            AIMessage(content=result.content)
        ]
    }