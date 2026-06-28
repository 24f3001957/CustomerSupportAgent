from langchain_core.messages import AIMessage
from llm.llm import llm


def billing_agent(state):

    question = state["query"].lower()

    prompt = f"""
You are the Billing Support Agent.

Help customers with:

- Payments
- Refunds
- Subscriptions
- Pricing
- Invoices

Memory Context:
{state["memory_context"]}

Knowledge Base Context:
{state["kb_context"]}

Customer Question:
{state["query"]}

Instructions:
- Answer professionally.
- Use only the supplied context.
- Never invent policies.
"""

    result = llm.invoke(prompt)

    approval_keywords = [
        "refund",
        "cancel subscription",
        "payment reversal",
        "delete account",
    ]

    requires_approval = any(
        keyword in question
        for keyword in approval_keywords
    )

    return {
        **state,
        "response": result.content,
        "requires_approval": requires_approval,
        "messages": [
            AIMessage(content=result.content)
        ]
    }