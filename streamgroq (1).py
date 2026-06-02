#Streamlit and Groq Chat Application

import streamlit as st
from groq import Groq
st.title("🤖 AI Agent with Groq ")

st.set_page_config(
  page_title="AI Agent with Groq",
  page_icon="🤖",
  layout="centered"
)
st.write("chat with Llama3 using Groq API")

#set groq Api key
api_key="enter_your_groq_api_key_here"

#AI memory
if "messages" not  in st.session_state:
    st.session_state.messages = []

#display old messages
for mesg in st.session_state.messages:
    with st.chat_message(mesg["role"]):
        st.write(mesg["content"])

#user input
user_input=st.chat_input("Enter your message here...")

if user_input and api_key:
    
    with st.chat_message("user"):
        st.write(user_input)
    st.session_state.messages.append(
        {
          "role": "user", 
         "content": user_input
        }
    )

    #groq client
    client = Groq(api_key=api_key)

    #generate AI Response
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=st.session_state.messages
   )
    ai_reply=response.choices[0].message.content

    with st.chat_message("assistant"):
       st.markdown(ai_reply)


    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_reply
        })

if not api_key:
    st.warning("Please enter your Groq API key to use the chat functionality.")