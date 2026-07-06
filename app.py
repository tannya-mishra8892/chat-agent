import streamlit as st
from graph import graph

st.set_page_config(
    page_title="Mini Chat Agent",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Mini Chat Agent")
st.write("Ask me anything!")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
user_input = st.chat_input("Type your message...")

if user_input:

    # Show user message
    st.chat_message("user").markdown(user_input)

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    # Run LangGraph
    result = graph.invoke(
        {
            "user_message": user_input,
            "ai_response": ""
        }
    )

    ai_response = result["ai_response"]

    # Show AI response
    with st.chat_message("assistant"):
        st.markdown(ai_response)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": ai_response
        }
    )