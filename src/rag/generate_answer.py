
import streamlit as st
from google import genai
from google.genai import types


MODEL_NAME = "gemini-3.5-flash-lite"


# -----------------------------------------
# LOAD SEPARATE API KEYS
# -----------------------------------------

def get_api_keys():

    api_keys = []

    for i in range(1, 11):

        key_name = f"GEMINI_API_KEY_{i}"

        key = st.secrets.get(key_name, "")

        if key and key.strip():
            api_keys.append(key.strip())

    return api_keys


# -----------------------------------------
# PREPARE DOCUMENT CONTEXT
# -----------------------------------------

def prepare_context(retrieved_documents):

    context_parts = []

    for index, doc in enumerate(retrieved_documents, 1):

        source = doc.metadata.get("source", "Unknown document")
        page = doc.metadata.get("page", "Not available")

        context_parts.append(f"""
DOCUMENT {index}
Source: {source}
Page: {page}

LEGAL TEXT:
{doc.page_content}
""")

    return "\n".join(context_parts)


# -----------------------------------------
# GENERATE ANSWER
# -----------------------------------------

def generate_answer(question, retrieved_documents):

    if not retrieved_documents:
        return "No relevant information found in the legal documents."

    api_keys = get_api_keys()

    if not api_keys:
        return "No Gemini API keys configured. Check Streamlit Secrets."

    context = prepare_context(retrieved_documents)

    prompt = f"""
You are IP-SAKTI Sahayak, an Indian Intellectual Property
knowledge assistant.

Answer using the supplied Indian legal documents.

QUESTION:
{question}

LEGAL DOCUMENTS:
{context}

RULES:
1. Use the supplied legal documents as your primary source.
2. Explain legal concepts in simple English.
3. Never invent legal sections or provisions.
4. If information is missing, say so honestly.
5. Mention actual document filenames and page numbers.
6. Do not provide unsupported legal conclusions.

FORMAT:

**Answer:**
Direct answer.

**Explanation:**
Simple explanation.

**Source:**
Document filename and page number.
"""

    errors = []

    for index, api_key in enumerate(api_keys, 1):

        try:

            client = genai.Client(api_key=api_key)

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt,
                config=types.GenerateContentConfig(
                    temperature=0.2
                )
            )

            if response and response.text:
                print(f"API key {index} succeeded.")
                return response.text.strip()

            errors.append(f"Key {index}: Empty response")

        except Exception as error:

            print(f"Key {index} failed: {error}")
            errors.append(f"Key {index}: {error}")

    return (
        "Gemini could not generate an answer.\n\n"
        + "\n".join(errors)
    )
