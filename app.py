
import streamlit as st

from src.rag.semantic_search import search_documents
from src.rag.generate_answer import generate_answer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="IP-SAKTI Sahayak",
    page_icon="⚖️",
    layout="wide"
)


# --------------------------------------------------
# INITIALIZE SESSION STATE
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# MAIN HEADING
# --------------------------------------------------

st.title("⚖️ IP-SAKTI Sahayak")

st.subheader(
    "AI Regulatory & Knowledge Assistant"
)

st.write(
    "Your intelligent assistant for "
    "Intellectual Property information."
)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("IP-SAKTI Navigation")

page = st.sidebar.radio(
    "Select a page",
    ["Home", "AI Assistant", "About"]
)


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

if page == "Home":

    st.header("Welcome to IP-SAKTI")

    st.write(
        "Explore intellectual property information "
        "with the help of AI."
    )

    st.info(
        "Ask questions about patents, trademarks, "
        "copyrights and industrial designs."
    )

    st.subheader("Key Features")

    st.markdown("""
    - AI-powered intellectual property assistant
    - Retrieval-Augmented Generation (RAG)
    - Knowledge retrieval from legal documents
    - Source-based answers with page references
    - Patent information
    - Trademark information
    - Copyright information
    - Industrial design information
    """)


# --------------------------------------------------
# AI ASSISTANT PAGE
# --------------------------------------------------

elif page == "AI Assistant":

    st.header("AI Knowledge Assistant")

    st.write(
        "Ask questions about Indian Intellectual Property laws."
    )

    st.caption(
        "Powered by ChromaDB, Sentence Transformers and Google Gemini."
    )

    # ----------------------------------------------
    # CLEAR CHAT
    # ----------------------------------------------

    if st.button("🗑️ Clear Chat"):

        st.session_state.messages = []

        st.rerun()


    # ----------------------------------------------
    # DISPLAY CHAT HISTORY
    # ----------------------------------------------

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

            if message["role"] == "assistant":

                sources = message.get("sources", [])

                if sources:

                    with st.expander("📚 View source documents"):

                        for source in sources:

                            st.markdown(
                                f"**Document:** {source['name']}"
                            )

                            st.markdown(
                                f"**Page:** {source['page']}"
                            )

                            st.caption(source["content"])

                            st.divider()


    # ----------------------------------------------
    # CHAT INPUT
    # ----------------------------------------------

    question = st.chat_input(
        "Ask your IP-related question..."
    )


    # ----------------------------------------------
    # PROCESS USER QUESTION
    # ----------------------------------------------

    if question:

        # Save user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        # Display user question
        with st.chat_message("user"):

            st.markdown(question)


        # Generate assistant response
        with st.chat_message("assistant"):

            with st.spinner(
                "Searching IP documents and generating answer..."
            ):

                try:

                    # STEP 1: RETRIEVE DOCUMENTS

                    retrieved_documents = search_documents(
                        question,
                        top_k=5
                    )


                    # STEP 2: CHECK RETRIEVED DOCUMENTS

                    if not retrieved_documents:

                        answer = (
                            "I could not find relevant information "
                            "in the available IP documents. "
                            "Please try rephrasing your question."
                        )

                        sources = []


                    else:

                        # STEP 3: GENERATE ANSWER USING GEMINI

                        answer = generate_answer(
                            question,
                            retrieved_documents
                        )


                        # STEP 4: PREPARE SOURCE REFERENCES

                        sources = []

                        for doc in retrieved_documents:

                            source_name = doc.metadata.get(
                                "source",
                                "Unknown document"
                            )

                            page = doc.metadata.get("page")

                            if page is not None:

                                try:
                                    page = int(page)
                                except (ValueError, TypeError):
                                    pass

                            sources.append({

                                "name": source_name,

                                "page": (
                                    page
                                    if page is not None
                                    else "Not available"
                                ),

                                "content": doc.page_content

                            })


                    # STEP 5: DISPLAY ANSWER

                    st.markdown(answer)


                    # STEP 6: DISPLAY SOURCES

                    if sources:

                        with st.expander(
                            "📚 View source documents"
                        ):

                            for source in sources:

                                st.markdown(
                                    f"**Document:** {source['name']}"
                                )

                                st.markdown(
                                    f"**Page:** {source['page']}"
                                )

                                st.caption(source["content"])

                                st.divider()


                    # STEP 7: SAVE ASSISTANT RESPONSE

                    st.session_state.messages.append({

                        "role": "assistant",

                        "content": answer,

                        "sources": sources

                    })


                except Exception as error:

                    error_message = (
                        f"Something went wrong: {error}"
                    )

                    st.error(error_message)

                    st.session_state.messages.append({

                        "role": "assistant",

                        "content": error_message,

                        "sources": []

                    })


# --------------------------------------------------
# ABOUT PAGE
# --------------------------------------------------

elif page == "About":

    st.header("About Our Project")

    st.write("""
    IP-SAKTI Sahayak is an AI-powered
    Regulatory and Knowledge Assistant.

    It helps users understand Intellectual Property
    concepts and information using AI and document retrieval.
    """)

    st.subheader("Technologies Used")

    st.markdown("""
    - Retrieval-Augmented Generation (RAG)
    - Agentic AI
    - Prompt Engineering
    - Google Gemini AI
    - ChromaDB Vector Database
    - Sentence Transformers
    - Python
    - Streamlit
    - Web Development
    """)

    st.caption(
        "CDS208 - Emerging Tools and Applications"
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "IP-SAKTI Sahayak | AI Regulatory & Knowledge Assistant"
)
