import streamlit as st
import urllib.request
import json

# Page Config
st.set_page_config(page_title="AI Python Tutor", page_icon="🐍")
st.title("🐍 Cloud-Ready AI Python Tutor")

# The URL needs to point to where Ollama is hosted. 
# (Currently set to localhost, which only works if running locally)
OLLAMA_URL = "http://localhost:11434/api/chat"

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hi! I am your AI Python Tutor. What do you want to build today?"}
    ]

# Display history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

# User Input
if user_query := st.chat_input("Ask your tutor..."):
    st.chat_message("user").write(user_query)
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    payload = {
        "model": "qwen2.5-coder:1.5b", # Ensure this matches your downloaded model
        "messages": st.session_state.messages,
        "stream": False
    }
    
    with st.chat_message("assistant"):
        with st.spinner("Writing your code..."):
            try:
                req = urllib.request.Request(
                    OLLAMA_URL, 
                    data=json.dumps(payload).encode('utf-8'), 
                    headers={'Content-Type':'application/json'}
                )
                with urllib.request.urlopen(req, timeout=120) as response:
                    res = json.loads(response.read().decode('utf-8'))
                    reply = res.get("message", {}).get("content", "Error parsing response")
                    st.write(reply)
                    st.session_state.messages.append({"role": "assistant", "content": reply})
            except Exception as e:
                st.error(f"Cannot connect to the AI model. Error: {e}")