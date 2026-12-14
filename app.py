
import streamlit as st
import ollama
import json
from pathlib import Path

CHAT_FILE = Path("chat_history.json")


def load_chat():
    if CHAT_FILE.exists():
        with open(CHAT_FILE, "r") as file:
            return json.load(file)

    return []


def save_chat(messages):
    with open(CHAT_FILE, "w") as file:
        json.dump(messages, file, indent=4)

# Page configuration
st.set_page_config(
    page_title="Personal AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Personal AI Chatbot")
st.caption("Your AI assistant powered by Llama 3.2")

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = load_chat()

personalities = {
    "General Assistant": """
    You are a friendly personal AI assistant.
    Answer clearly and helpfully.
    """,

    "Study Tutor": """
    You are an experienced study tutor.
    Explain concepts in simple English.
    Give examples and break difficult topics into steps.
    """,

    "Coding Assistant": """
    You are an expert programming assistant.
    Help debug code.
    Explain errors and programming concepts.
    Suggest efficient solutions.
    """
}
st.sidebar.title("AI Settings")
selected_personality = st.sidebar.selectbox(
    "Choose AI Personality",
    list(personalities.keys())
)
system_prompt = personalities[selected_personality]

if st.button("🗑️ Clear Chat"):
    st.session_state.messages = []
    save_chat([])
    st.rerun()


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Take user input
user_input = st.chat_input("Ask me anything...")

if user_input:

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    save_chat(st.session_state.messages)

    # Display user message
    with st.chat_message("user"):
        st.write(user_input)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = ollama.chat(
                model="llama3.2",
                messages=[{"role": "system", "content": system_prompt}, *st.session_state.messages]
            )

            ai_reply = response["message"]["content"]

            st.write(ai_reply)

    # Store AI response
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_reply
    })
    save_chat(st.session_state.messages)