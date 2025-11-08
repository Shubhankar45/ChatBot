import streamlit as st
import os
from dotenv import load_dotenv
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain_groq import ChatGroq
# Load environment variables
load_dotenv()
api_key = os.getenv('GROQ_API_KEY')

# Initialize model
llm = ChatGroq(
    api_key=api_key,
    model='llama-3.3-70b-versatile',
    temperature=0.7,
    max_tokens=512
)

# Create conversation chain with memory
memory = ConversationBufferMemory()
chain = ConversationChain(llm=llm, memory=memory)

# Streamlit UI
st.set_page_config(page_title="Groq Chatbot", page_icon="🤖")
st.title("GenZ Chatbot")
st.caption("Powered by Llama 3.3 70B (Groq) + LangChain + Streamlit")

# Initialize session state for conversation
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if user_input := st.chat_input("Type your message..."):
    # Display user message
    st.chat_message("user").markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})

    # Get bot response
    response = chain.invoke(user_input)
    bot_reply = response["response"]

    # Display bot reply
    with st.chat_message("assistant"):
        st.markdown(bot_reply)

    st.session_state.messages.append({"role": "assistant", "content": bot_reply})
