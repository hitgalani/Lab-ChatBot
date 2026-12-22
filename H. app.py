
import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage, AIMessage
import os

os.environ["OPENAI_API_KEY"] = "YOUR_API_KEY"

st.title("My AI Chatbot")

llm = ChatOpenAI(model="gpt-4o-mini")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask something...")

if user_input:
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    with st.chat_message("user"):
        st.write(user_input)

    history = []

    for message in st.session_state.messages:
        if message["role"] == "user":
            history.append(HumanMessage(
                content=message["content"]
            ))
        else:
            history.append(AIMessage(
                content=message["content"]
            ))

    response = llm.invoke(history)

    answer = response.content

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    with st.chat_message("assistant"):
        st.write(answer)
