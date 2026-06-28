import streamlit as st
from langchain_core.messages import HumanMessage

from workflow import graph
from memory.database import create_tables
from memory.memory_store import initialize_memory_store


# -------------------------
# Initialization
# -------------------------

@st.cache_resource
def initialize():

    create_tables()
    initialize_memory_store()

    return True


initialize()


# -------------------------
# Page Config
# -------------------------

st.set_page_config(
    page_title="ABC Technologies Support",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 ABC Technologies Customer Support")
st.caption("Powered by LangGraph + Ollama + FAISS + Memory RAG")


# -------------------------
# Sidebar
# -------------------------

with st.sidebar:

    st.header("System")

    st.success("LLM Loaded")
    st.success("Knowledge Base Ready")
    st.success("Memory Ready")

    st.divider()

    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()


# -------------------------
# Chat History
# -------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -------------------------
# User Input
# -------------------------

query = st.chat_input("Ask a question...")


if query:

    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):

        st.markdown(query)

    state = {

        "messages":[
            HumanMessage(content=query)
        ],

        "query":query,

        "name":None,

        "query_category":"",

        "memory_context":"",

        "kb_context":"",

        "response":"",

        "requires_approval":False,

        "approved":False,
    }

    with st.spinner("Thinking..."):

        result = graph.invoke(state)

    # -------------------------
    # Human Approval
    # -------------------------

    if result.get("requires_approval", False):

        st.warning("⚠ Human approval required.")

        st.markdown(result["response"])

        col1, col2 = st.columns(2)

        with col1:

            approve = st.button("✅ Approve")

        with col2:

            reject = st.button("❌ Reject")

        if approve:

            result["approved"] = True

        elif reject:

            result["response"] = (
                "Your request was not approved by a human reviewer."
            )

    with st.chat_message("assistant"):

        st.markdown(result["response"])

    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":result["response"]
        }
    )