import streamlit as st
from src.chatbot_logic import get_chat_response

st.set_page_config(page_title="🌍 Travel Chatbot", page_icon="✈️", layout="wide")

# --- Custom CSS for chat layout ---
st.markdown("""
    <style>
    /* Overall background */
    .main {
        background-color: #e8f0f8;
        padding: 1.5rem;
        font-family: 'Segoe UI', sans-serif;
    }

    /* Chat container */
    .chat-container {
        display: flex;
        flex-direction: column;
        gap: 10px;
        padding: 10px;
        border-radius: 12px;
        max-width: 80%;
        margin: auto;
    }

    /* User messages */
    .user-message {
        align-self: flex-end;
        background-color: #DCF8C6;
        color: #111;
        padding: 10px 15px;
        border-radius: 16px 16px 0 16px;
        max-width: 70%;
        box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
    }

    /* Bot messages */
    .bot-message {
        align-self: flex-start;
        background-color: #ffffff;
        color: #111;
        padding: 10px 15px;
        border-radius: 16px 16px 16px 0;
        max-width: 70%;
        border: 1px solid #ddd;
        box-shadow: 1px 1px 5px rgba(0,0,0,0.1);
    }

    /* Chat header */
    .chat-header {
        text-align: center;
        padding: 0.5rem;
        margin-bottom: 1rem;
    }

    /* Scrollable chat area */
    .scroll-box {
        max-height: 70vh;
        overflow-y: auto;
        padding-right: 10px;
    }
    </style>
""", unsafe_allow_html=True)


# --- UI Header ---
st.markdown("<div class='chat-header'><h1>🌍 Travel Chatbot</h1><p>✈️ Ask about destinations, flights, or travel tips!</p></div>", unsafe_allow_html=True)

# Initialize session state for messages
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Chat container ---
st.markdown("<div class='chat-container scroll-box'>", unsafe_allow_html=True)

for msg in st.session_state.messages:
    if msg["role"] == "user":
        st.markdown(f"<div class='user-message'><b>🧍‍♂️ You:</b><br>{msg['content']}</div>", unsafe_allow_html=True)
    else:
        st.markdown(f"<div class='bot-message'><b>🤖 Assistant:</b><br>{msg['content']}</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)

# --- Input field ---
user_input = st.chat_input("Type your question here...")

if user_input:
    # Add user message
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Generate response
    with st.spinner("🤔 Thinking..."):
        response = get_chat_response(user_input)

    # Add bot message
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()
