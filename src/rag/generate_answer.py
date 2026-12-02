
import os
import time

import streamlit as st
from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

MODEL_NAME = "gemini-3.5-flash"

API_KEY_NAMES = [
    "GEMINI_API_KEY_1",
    "GEMINI_API_KEY_2",
    "GEMINI_API_KEY_3",
]


def get_api_keys():
    """Load configured Gemini API keys securely."""

    api_keys = []

    for name in API_KEY_NAMES:

        key = os.getenv(name)

        if not key:
            try:
                key = st.secrets.get(name)
            except Exception:
                key = None

        if key and key.strip() and key.strip() not in api_keys:
            api_keys.append(key.strip())

    # Backward compatibility with the original single API key.
    if not api_keys:

        key = os.getenv("GEMINI_API_KEY")

        if not key:
            try:
                key = st.secrets.get("GEMINI_API_KEY")
            except Exception:
                key = None

        if key and key.strip():
            api_keys.append(key.strip())

    if not api_keys:
        raise ValueError(
            "No Gemini API keys found. "
            "Configure GEMINI_API_KEY_1, "
            "GEMINI_API_KEY_2 or GEMINI_API_KEY_3 "
            "in Streamlit Secrets."
        )

    return api_keys


# ==========================================
# 2. GEMINI API WITH AUTOMATIC FALLBACK
# ==========================================

def generate_with_fallback(prompt):

    api_keys = get_api_keys()

    last_error = None

    for key_index, api_key in enumerate(api_keys):

        print(
            f"Trying Gemini API key {key_index + 1}"
        )

        client = genai.Client(api_key=api_key)

        # Maximum two attempts for each key.
        for attempt in range(2):

            try:

                response = client.models.generate_content(
                    model=MODEL_NAME,
                    contents=prompt
                )

                if response.text:
                    return response.text

                last_error = Exception(
                    "Gemini returned an empty response."
                )
                break

            except Exception as error:

                last_error = error
                error_message = str(error).upper()

                status = (
                    getattr(error, "code", None)
                    or getattr(error, "status_code", None)
                )

                is_temporary = (
                    status in (408, 429, 500, 502, 503, 504)
                    or any(code in error_message for code in [
                        "408",
                        "429",
                        "500",
                        "502",
                        "503",
                        "504",
                        "UNAVAILABLE",
                        "RESOURCE_EXHAUSTED",
                        "INTERNAL"
                    ])
                )

                is_auth_error = (
                    status in (401, 403)
                    or any(code in error_message for code in [
                        "UNAUTHENTICATED",
                        "PERMISSION_DENIED",
                        "API KEY NOT VALID",
                        "INVALID API KEY"
                    ])
                )

                if is_temporary:

                    if attempt == 0:

                        wait_time = 2 ** (attempt + 1)

                        print(
                            f"Temporary Gemini error. "
                            f"Retrying key {key_index + 1} "
                            f"after {wait_time} seconds."
                        )

                        time.sleep(wait_time)
                        continue

                    # This key failed twice.
                    # Try the next configured key.
                    print(
                        f"Key {key_index + 1} failed. "
                        "Trying the next API key."
                    )
                    break

                if is_auth_error:

                    print(
                        f"Key {key_index + 1} "
                        "has an authentication or permission error. "
                        "Trying the next key."
                    )
                    break

                # Do not hide unrelated programming errors.
                raise

    raise RuntimeError(
        "All configured Gemini API keys failed. "
        "Please try again later. "
        f"Last error: {last_error}"
    )


# ==========================================
# 3. GENERATE ANSWER
# ==========================================

def generate_answer(question, retrieved_documents):

    if not retrieved_documents:
        return (
            "I could not find relevant information "
            "in the available legal documents. "
            "Please try rephrasing your question."
        )

    # ======================================
    # 4. PREPARE DOCUMENT CONTEXT
    # ======================================

    context_parts = []

    for index, doc in enumerate(retrieved_documents, 1):

        source = doc.metadata.get(
            "source", "Unknown document"
        )

        # Do not add 1 to the page number.
        page = doc.metadata.get(
            "page", "Not available"
        )

        content = doc.page_content

        context_parts.append(
            f"""
DOCUMENT {index}

Source: {source}
Page: {page}

LEGAL TEXT:
{content}
"""
        )

    context = "\n".join(context_parts)

    # ======================================
    # 5. BUILD GEMINI PROMPT
    # ======================================

    prompt = f"""
You are IP-SAKTI Sahayak, an intelligent
Indian Intellectual Property knowledge assistant.

Your task is to answer the user's question
accurately using the supplied legal documents.

USER QUESTION:
{question}

RETRIEVED LEGAL DOCUMENTS:
{context}

IMPORTANT ANSWERING RULES:

1. Read ALL the retrieved document excerpts carefully.

2. First identify whether the retrieved text
   contains information that answers the question.

3. If a legal definition is present, explain that
   definition directly. Do not claim that the
   definition is missing.

4. If the definition continues across multiple
   excerpts, combine the relevant parts.

5. Explain legal language in simple, understandable
   English without changing its legal meaning.

6. For comparison questions, compare the relevant
   information found in the supplied documents.

7. Give examples only when they are supported by
   the documents or clearly label them as illustrative.

8. Never invent legal sections, provisions,
   page numbers or facts.

9. If the documents provide only part of the answer,
   explain what is available and clearly mention
   what information is missing.

10. If the documents genuinely do not contain
    relevant information, say so honestly.

11. Cite the actual source filename and page number
    supplied with each relevant excerpt.
    Do not change the page numbers.

12. Do not confuse trademark definitions with
    trademark infringement or registration rules.

ANSWER FORMAT:

**Answer:**
Give a direct answer to the question.

**Explanation:**
Explain the relevant legal information in
simple language.

**Source:**
Mention the document filename and page number.

Keep the answer clear, useful and relevant.
Do not unnecessarily repeat the question.
"""

    # ======================================
    # 6. GENERATE ANSWER USING FALLBACK
    # ======================================

    try:

        return generate_with_fallback(prompt)

    except Exception as error:

        print(f"Gemini generation error: {error}")

        return (
            "Sorry, IP-SAKTI Sahayak is temporarily "
            "unable to generate your answer.\n\n"
            "The document retrieval process may have "
            "worked, but the Gemini API request failed. "
            "Please try again later.\n\n"
            f"Technical details: {str(error)}"
        )
