
import streamlit as st
from src.chatbot import ChatBot

# Page configuration
st.set_page_config(
    page_title="RAG Dataset Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Application heading
st.title("🤖 RAG-Based Dataset Chatbot")

st.caption(
    "Ask questions and get answers from the university FAQ dataset."
)

st.divider()

# Load chatbot only once
@st.cache_resource
def load_chatbot():
    return ChatBot()

bot = load_chatbot()

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask me something about the university...")

if question:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # Generate chatbot response
    with st.chat_message("assistant"):
        with st.spinner("Searching the dataset..."):
            response = bot.get_response(question)

        st.write(response)

    # Save assistant response
    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# Sidebar
with st.sidebar:
    st.header("About this chatbot")
    st.write(
        "This application uses Retrieval-Augmented Generation "
        "(RAG) concepts with Sentence Transformers and ChromaDB."
    )

    st.write("**Technologies used:**")
    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Sentence Transformers")
    st.write("- ChromaDB")

    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()
