
from langchain_core.documents import Document
from generate_answer import generate_answer

# Sample retrieved document
# Replace this text with a verified passage
# extracted from your actual Patents Act PDF.

documents = [
    Document(
        page_content="""
        INSERT A VERIFIED PASSAGE FROM YOUR
        PATENTS ACT PDF HERE.
        """,
        metadata={
            "source": "Patents_Act.pdf",
            "page": 0
        }
    )
]

# User question
question = "What is a patent?"

# Generate answer
answer = generate_answer(
    question,
    documents
)

print("\nIP-SAKTI ANSWER:")
print(answer)

