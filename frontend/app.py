
import os
import requests
import streamlit as st

API_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:8000")

st.set_page_config(
    page_title="RAG Document Assistant",
    page_icon="📚",
    layout="centered"
)

st.title("📚 RAG Document Assistant")
st.caption("Ask questions and get answers from your documents.")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if message.get("sources"):
            st.caption("Sources: " + ", ".join(message["sources"]))

question = st.chat_input("Ask a question about your documents...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Searching documents and generating answer..."):
            try:
                response = requests.post(
                    f"{API_URL}/query",
                    json={"question": question, "top_k": 3},
                    timeout=180
                )
                response.raise_for_status()
                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    st.markdown("**📎 Sources**")
                    for source in sources:
                        st.write(f"- {source}")
                else:
                    st.caption("No sources were returned.")

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the backend. Make sure the API server is running.")
            except requests.exceptions.Timeout:
                st.error("The request timed out. Please try again.")
            except requests.exceptions.HTTPError as error:
                st.error(f"Backend error: {error}")
            except Exception as error:
                st.error(f"Unexpected error: {error}")

if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
