import streamlit as st
import httpx

API_URL = "https://agent-production-5a69.up.railway.app/chat"
USER_ID = "streamlit-user"

st.title("Chat with Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

if prompt := st.chat_input("Type a message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = httpx.post(API_URL, json={"user_id": USER_ID, "message": prompt}, timeout=60)
            reply = response.json()["response"]
        st.write(reply)
    st.session_state.messages.append({"role": "assistant", "content": reply})
