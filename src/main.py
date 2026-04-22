import streamlit as st
from graph.workflow import run_workflow

# Page config
st.set_page_config(page_title="AI Study Assistant", layout="centered")

# Title
st.markdown("<h1 style='text-align: center;'>AI Study Assistant 🤖</h1>", unsafe_allow_html=True)

# Session state
if "history" not in st.session_state:
    st.session_state.history = []

# Chat container (scrollable)
chat_container = st.container()

# Input box (bottom)
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Ask something...", placeholder="Type your question here...")
    submit = st.form_submit_button("Send")

# Handle input
if submit and user_input:
    response = run_workflow(user_input)
    st.session_state.history.append((user_input, response))

# Display chat
with chat_container:
    for user, bot in st.session_state.history:
        st.markdown(f"""
        <div style='
            background-color:#1e1e1e;
            padding:10px;
            border-radius:10px;
            margin-bottom:10px;
        '>
            <b>You:</b> {user}
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div style='
            background-color:#2a2a2a;
            padding:10px;
            border-radius:10px;
            margin-bottom:15px;
        '>
            <b>Bot:</b> {bot}
        </div>
        """, unsafe_allow_html=True)

# Sidebar (optional controls)
with st.sidebar:
    st.header("Settings ")
    if st.button("Clear Chat"):
        st.session_state.history = []