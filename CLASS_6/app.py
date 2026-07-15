import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()
st.title("The AI Bot")
st.write("Welcome to the AI Bot! This application allows you to interact with an AI model that can respond in different personalities. Choose a personality and intensity from the sidebar, enter your message, and see how the AI responds!")

@st.cache_resource
def get_ai_client():
    return genai.Client(api_key=os.getenv("GENAI_API_KEY"))

client = get_ai_client()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "gemini_chat" not in st.session_state:
    st.session_state.gemini_chat = client.chats.create(model="gemini-2.5-flash")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if user_message := st.chat_input("Enter your message here..."):
    
    with st.chat_message("user"):
        st.write(user_message)

    st.session_state.messages.append({"role": "user", "content": user_message})
    with st.spinner("Generating response..."):
        response = st.session_state.gemini_chat.send_message(user_message)
    
    with st.chat_message("assistant"):
        st.write(response.text)
    
    st.session_state.messages.append({"role": "assistant", "content": response.text})