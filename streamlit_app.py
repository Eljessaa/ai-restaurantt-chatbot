import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# load env
load_dotenv(dotenv_path=".env")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENAI_API_KEY"),
    default_headers={
        "HTTP-Referer": "http://localhost",
        "X-Title": "AI Chatbot Project"
    }
)

# load business data
with open("data.txt", "r") as f:
    business_data = f.read()

# page config
st.set_page_config(page_title="AI Restaurant Chatbot", page_icon="🍔")

st.title("🍔 Prishtina Bites AI Assistant")

# memory (chat history)
if "messages" not in st.session_state:
    st.session_state.messages = []

# display chat
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# user input
user_input = st.chat_input("Ask something...")

if user_input:
    # show user msg
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # create prompt with memory
    conversation = "\n".join(
        [f"{m['role']}: {m['content']}" for m in st.session_state.messages]
    )

    prompt = f"""
    You are a helpful restaurant assistant.

    Business info:
    {business_data}

    Conversation:
    {conversation}

    Answer naturally.
    """

    # AI response
    response = client.chat.completions.create(
        model="meta-llama/llama-3-8b-instruct",
        messages=[{"role": "user", "content": prompt}]
    )

    bot_reply = response.choices[0].message.content

    # save bot msg
    st.session_state.messages.append({"role": "assistant", "content": bot_reply})

    # show bot msg
    with st.chat_message("assistant"):
        st.markdown(bot_reply)