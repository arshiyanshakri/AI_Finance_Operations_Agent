import streamlit as st
from agent import run_agent


# Configure web application
st.set_page_config(
    page_title="AI Finance Agent",
    page_icon="💰",
    layout="centered"
)


# Application heading
st.title("💰 AI Finance Agent")

st.caption(
    "Your intelligent assistant for invoices, "
    "payments and customer balances."
)


# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []


# Sidebar
with st.sidebar:

    st.header("Finance Assistant")

    st.markdown("""
    **Available capabilities**

    - Retrieve overdue invoices
    - Check customer balances
    - Summarize outstanding payments
    - Draft payment reminders
    """)

    if st.button("Clear Chat"):
        st.session_state.messages = []


# Display previous messages
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# Accept user input
user_query = st.chat_input("Ask me about your finances...")


if user_query:

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_query)

    # Store user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_query
    })

    # Generate AI response
    with st.chat_message("assistant"):

        try:
            with st.spinner("Thinking..."):

                response = run_agent(user_query)

            st.markdown(response)

            # Store AI response
            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })

        except Exception as e:
            st.error(f"An error occurred: {e}")