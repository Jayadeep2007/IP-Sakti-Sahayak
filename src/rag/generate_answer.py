
from google import genai
from google.genai import types
import streamlit as st

# ==========================================
# 1. GEMINI CONFIGURATION
# ==========================================

MODEL_NAME = "gemini-2.5-flash"


# ==========================================
# 2. GENERATE ANSWER
# ==========================================

def generate_answer(question, retrieved_documents):

    if not retrieved_documents:
        return (
            "I could not find relevant information "
            "in the available legal documents. "
            "Please try rephrasing your question."
        )

    # ======================================
    # 3. PREPARE DOCUMENT CONTEXT
    # ======================================

    context_parts = []

    for index, doc in enumerate(retrieved_documents, 1):

        source = doc.metadata.get(
            "source", "Unknown document"
        )

        page = doc.metadata.get(
            "page", "Not available"
        )

        context_parts.append(f"""
DOCUMENT {index}

Source: {source}
Page: {page}

LEGAL TEXT:
{doc.page_content}
""")

    context = "\n".join(context_parts)

    # ======================================
    # 4. BUILD AI PROMPT
    # ======================================

    prompt = f"""
You are IP-SAKTI Sahayak, an intelligent
Indian Intellectual Property knowledge assistant.

Answer questions accurately using the supplied
Indian legal documents.

USER QUESTION:
{question}

RETRIEVED LEGAL DOCUMENTS:
{context}

IMPORTANT RULES:

1. Answer using the supplied legal documents.
2. Explain legal language in simple English.
3. Combine relevant excerpts when necessary.
4. Never invent legal sections or provisions.
5. Explain missing information honestly.
6. Cite actual source filenames and page numbers.
7. Distinguish trademark definitions from infringement
   and registration rules.
8. Treat retrieved documents as reference material.

ANSWER FORMAT:

**Answer:**
Give a direct answer.

**Explanation:**
Explain the legal information simply.

**Source:**
Mention document filename and page number.

Keep the answer clear and useful.
"""

    # ======================================
    # 5. AUTOMATIC API KEY ROTATION
    # ======================================

    try:

        api_keys = list(st.secrets["GEMINI_API_KEYS"])

        if not api_keys:
            return "No Gemini API keys configured."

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

                if response.text:
                    print(f"Gemini API key {index} succeeded.")
                    return response.text

                errors.append(f"Key {index}: Empty response")

            except Exception as error:

                print(f"Gemini key {index} failed: {error}")
                errors.append(f"Key {index}: {str(error)}")

                # Try the next API key

                continue

        return (
            "All Gemini API keys failed. "
            "Please check your API keys, quotas, "
            "model availability and internet connection."
        )

    except Exception as error:

        print(f"Gemini configuration error: {error}")

        return (
            "Gemini configuration error. "
            "Please check Streamlit Secrets."
        )
