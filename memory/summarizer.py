from llm.llm import llm


def summarize_interaction(user_msg: str, assistant_msg: str) -> str:

    prompt = f"""
You are creating long-term memory for an AI customer support assistant.

Extract the important information from this interaction.

Return ONLY the following format.

FACTS:
- Customer Name: <name if mentioned else Unknown>
- Issue Category: <Sales/Billing/Technical/Account/General>
- Important Facts:
  - ...

SUMMARY:
One concise sentence describing the interaction.

Interaction:

Customer:
{user_msg}

Assistant:
{assistant_msg}
"""

    response = llm.invoke(prompt)

    return response.content.strip()