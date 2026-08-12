import os
import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv

# Load secret environment variables safely
load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")

# Initialize the OpenAI client connection
client = OpenAI(api_key=api_key)

# Configure the visual style of the web page
st.set_page_config(page_title="AI Chatbot", page_icon="🤖")
st.title("Custom AI Chatbot")
st.caption("A smart, conversational assistant powered by OpenAI.")

# Initialize persistent session memory for chat logs
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": "You are a helpful and polite AI assistant."}
    ]

# Display the existing conversation history dynamically
for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

# Capture and process new user messages 
if user_input := st.chat_input("What is on your mind?"):
    # Render user query instantly on the frontend
    with st.chat_message("user"):
        st.markdown(user_input)
    
    # Save user input to the historical data log
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Query the Large Language Model using historical context
    with st.chat_message("assistant"):
        try:
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.messages,
                temperature=0.7
            )
            ai_response = response.choices[0].message.content
            st.markdown(ai_response)
            
            # Save AI response to the historical data log
            st.session_state.messages.append({"role": "assistant", "content": ai_response})
            
        except Exception as e:
            st.error(f"An API error occurred: {str(e)}")

