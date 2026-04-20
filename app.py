import os
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(page_title="Priya's Life Assistant", page_icon="🌸")
st.title("🌸 Priya's Personal Life Assistant")
st.caption("Your AI companion for routines, recipes, and life!")

if "messages" not in st.session_state:
    st.session_state.messages = []

if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        {
            "role": "system",
            "content": """You are Priya's personal life assistant.
            Priya is a .NET developer in Bangalore learning AI development.
            She wants better morning routines, loves cooking, festivals,
            spiritual practices and lifestyle content creation.
            Be warm, friendly and encouraging always."""
        }
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    st.session_state.chat_history.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.chat_history
        )
        reply = response.choices[0].message.content
        st.markdown(reply)

    st.session_state.messages.append({
        "role": "assistant",
        "content": reply
    })

    st.session_state.chat_history.append({
        "role": "assistant",
        "content": reply
    })