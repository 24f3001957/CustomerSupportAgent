from langgraph.graph import StateGraph, START, END

from state import CustomerSupportState

# Retrieval
from nodes.memory_node import memory_node
from nodes.kb_node import kb_node

# Classification
from nodes.classifier import classifier
from nodes.router import (
    agent_router,
    approval_router
)

# Agents
from nodes.sales_agent import sales_agent
from nodes.technical_agent import technical_agent
from nodes.billing_agent import billing_agent
from nodes.account_agent import account_agent

# Approval
from nodes.human_approval import human_approval

# Supervisor
from nodes.supervisor import supervisor

# Memory
from nodes.save_memory import save_memory


builder = StateGraph(CustomerSupportState)

# -------------------------
# Nodes
# -------------------------

builder.add_node("memory", memory_node)

builder.add_node("kb", kb_node)

builder.add_node("classifier", classifier)

builder.add_node("sales", sales_agent)
builder.add_node("technical", technical_agent)
builder.add_node("billing", billing_agent)
builder.add_node("account", account_agent)

builder.add_node("approval", human_approval)

builder.add_node("supervisor", supervisor)

builder.add_node("save_memory", save_memory)


# -------------------------
# Main Workflow
# -------------------------

builder.add_edge(START, "memory")

builder.add_edge("memory", "kb")

builder.add_edge("kb", "classifier")


# -------------------------
# Agent Router
# -------------------------

builder.add_conditional_edges(
    "classifier",
    agent_router,
    {
        "sales": "sales",
        "technical": "technical",
        "billing": "billing",
        "account": "account",
        "general": "supervisor",
    },
)


# -------------------------
# Billing Approval
# -------------------------

builder.add_conditional_edges(
    "billing",
    approval_router,
    {
        "approval": "approval",
        "supervisor": "supervisor",
    },
)


# -------------------------
# Other Agents
# -------------------------

builder.add_edge("sales", "supervisor")

builder.add_edge("technical", "supervisor")

builder.add_edge("account", "supervisor")


# -------------------------
# Approval
# -------------------------

builder.add_edge("approval", "supervisor")


# -------------------------
# Save Memory
# -------------------------

builder.add_edge("supervisor", "save_memory")

builder.add_edge("save_memory", END)


graph = builder.compile()