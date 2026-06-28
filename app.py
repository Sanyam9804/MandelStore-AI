import streamlit as st
from agent import run_agent

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="MandelStore AI",
    page_icon="🛍️",
    layout="wide",
)

# =====================================================
# CUSTOM CSS
# =====================================================

st.markdown("""
<style>

.block-container{
    padding-top:2rem;
    padding-bottom:2rem;
}

h1{
    color:#2563eb;
    font-weight:700;
}

.stChatMessage{
    border-radius:12px;
    padding:8px;
}

footer{
    visibility:hidden;
}


</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:

    st.title("🛍️ MandelStore AI")

    st.caption("AI Powered Customer Support Assistant")

    st.divider()

    st.subheader("💡 Example Questions")

    if st.button("📦 Where is order ORD-1002?", use_container_width=True):
        st.session_state.example = "Where is order ORD-1002?"

    if st.button("👟 Show me shoes", use_container_width=True):
        st.session_state.example = "Show me shoes"

    if st.button("🛒 Tell me about product P101", use_container_width=True):
        st.session_state.example = "Tell me about product P101"

    if st.button("💰 Is there a cheaper alternative to my order ORD-1002?", use_container_width=True):
        st.session_state.example = "Is there a cheaper alternative to my order ORD-1002?"

    st.divider()

    st.subheader("🚀 Features")

    st.success("""
✅ Order Tracking

✅ Product Details

✅ Product Search

✅ Cheaper Alternatives

✅ Tool Chaining

✅ Google Gemini AI
""")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption("Powered by Python • Streamlit • Gemini 2.5 Flash")

# =====================================================
# HEADER
# =====================================================

st.title("🛍️ MandelStore AI")

st.caption("Agentic Customer Support Assistant")

# =====================================================
# SESSION STATE
# =====================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "example" not in st.session_state:
    st.session_state.example = ""

# =====================================================
# CHAT HISTORY
# =====================================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

# =====================================================
# INPUT
# =====================================================

prompt = st.chat_input(
    "Ask your shopping question..."
)

if not prompt and st.session_state.example:

    prompt = st.session_state.example
    st.session_state.example = ""

# =====================================================
# CHAT
# =====================================================

if prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):

        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("🤖 Thinking..."):

            answer = run_agent(prompt)

            st.markdown(answer)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })
