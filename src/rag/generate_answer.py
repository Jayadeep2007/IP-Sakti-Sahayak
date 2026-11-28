
import os
import time

from dotenv import load_dotenv
from google import genai


# ==========================================
# 1. LOAD GEMINI API
# ==========================================

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Check your .env file."
    )

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash"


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

        # IMPORTANT: Do not add 1.
        # Your extracted page numbers are already stored.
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
    # 4. BUILD THE GEMINI PROMPT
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
    # 5. CALL GEMINI API
    # ======================================

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            if response.text:
                return response.text

            return (
                "Gemini returned an empty response. "
                "Please try again."
            )

        except Exception as error:

            error_message = str(error)

            if (
                "503" in error_message
                or "UNAVAILABLE" in error_message
            ):

                if attempt < 2:
                    print(
                        "Gemini is busy. Retrying..."
                    )

                    time.sleep(5 * (attempt + 1))
                    continue

            return (
                "Unable to generate an answer. "
                f"Error: {error_message}"
            )

    return "Gemini is temporarily unavailable."
