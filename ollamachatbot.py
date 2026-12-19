import ollama
import streamlit as st

st.title("Ollama Chatbot")

prompt = st.text_input("Enter your prompt:")

if st.button("Ask any question"):
    if prompt:
        
        response = ollama.chat(
            model="llama3.2:3b",  # <-- Updated to match the exact tag
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
        )
        st.write(response["message"]["content"])
    else:
        st.warning("Please enter a prompt first.")
