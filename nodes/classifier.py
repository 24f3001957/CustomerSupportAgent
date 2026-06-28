from llm.llm import llm


def classifier(state):

    question = state["messages"][-1].content

    prompt = f"""
Classify the customer's query into exactly ONE category.

Categories:

- sales
- technical
- billing
- account
- general

Use "general" if the query does not clearly belong to any of the other categories.

Return ONLY the category.

Customer Query:
{question}
"""

    result = llm.invoke(prompt)

    category = result.content.strip().lower()

    # Safety fallback
    valid_categories = {
        "sales",
        "technical",
        "billing",
        "account",
        "general"
    }

    if category not in valid_categories:
        category = "technical"

    return {
        **state,
        "query_category": category
    }