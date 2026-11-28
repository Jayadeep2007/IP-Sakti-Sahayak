
import json
import re
from pathlib import Path

import chromadb
from sentence_transformers import SentenceTransformer
from langchain_core.documents import Document


# ==========================================
# 1. CONNECT TO CHROMADB
# ==========================================

client = chromadb.PersistentClient(
    path="data/chroma_db"
)

collection = client.get_collection(
    name="ip_sakti_documents"
)


# ==========================================
# 2. LOAD EMBEDDING MODEL
# ==========================================

print("Loading embedding model...")

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ==========================================
# 3. LOAD ORIGINAL DOCUMENT CHUNKS
# ==========================================

CHUNKS_FILE = Path("data/chunks/chunks.json")

with open(CHUNKS_FILE, "r", encoding="utf-8") as file:
    all_chunks = json.load(file)


# ==========================================
# 4. NORMALIZE TEXT
# ==========================================

def normalize_text(text):

    text = text.lower()

    # Handle curly quotation marks
    text = (
        text.replace("“", " ")
        .replace("”", " ")
        .replace('"', " ")
        .replace("‘", " ")
        .replace("’", " ")
    )

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# ==========================================
# 5. SEARCH DOCUMENTS
# ==========================================

def search_documents(query, top_k=5):

    retrieved_documents = []
    seen = set()

    # --------------------------------------
    # A. SEMANTIC SEARCH
    # --------------------------------------

    total_chunks = collection.count()

    if total_chunks > 0:

        query_embedding = model.encode(
            [query]
        ).tolist()

        results = collection.query(
            query_embeddings=query_embedding,
            n_results=min(15, total_chunks),
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        documents = results.get("documents", [[]])[0]
        metadatas = results.get("metadatas", [[]])[0]
        distances = results.get("distances", [[]])[0]

        for text, metadata, distance in zip(
            documents,
            metadatas,
            distances
        ):

            if not text:
                continue

            key = (
                metadata.get("source"),
                metadata.get("page"),
                text
            )

            if key not in seen:

                seen.add(key)

                doc = Document(
                    page_content=text,
                    metadata={
                        **metadata,
                        "distance": float(distance),
                        "retrieval_type": "semantic"
                    }
                )

                retrieved_documents.append(doc)

    # --------------------------------------
    # B. DETECT DEFINITION QUESTIONS
    # --------------------------------------

    definition_question = bool(
        re.search(
            r"\b(what is|define|definition|meaning of)\b",
            query.lower()
        )
    )

    # --------------------------------------
    # C. FIND TRADEMARK DEFINITION
    # --------------------------------------

    trademark_question = bool(
        re.search(
            r"trade\s*marks?",
            query.lower()
        )
    )

    if definition_question and trademark_question:

        definition_documents = []

        for item in all_chunks:

            source = item.get("source", "")
            content = item.get("text", "")

            normalized = normalize_text(content)

            # Match the legal definition
            is_definition = bool(
                re.search(
                    r"trade\s*marks?\s+means\s+(?:a|an)\s+mark",
                    normalized
                )
            )

            if is_definition:

                definition_documents.append(item)

                # Retrieve the following page too,
                # because the definition continues there.
                next_page = item.get("page", 0) + 1

                for next_item in all_chunks:

                    if (
                        next_item.get("source") == source
                        and next_item.get("page") == next_page
                    ):

                        definition_documents.append(next_item)
                        break

        # Add definition chunks before semantic results
        for item in definition_documents:

            key = (
                item.get("source"),
                item.get("page"),
                item.get("text")
            )

            if key not in seen:

                seen.add(key)

                doc = Document(
                    page_content=item["text"],
                    metadata={
                        "source": item["source"],
                        "page": item["page"],
                        "distance": 0.0,
                        "retrieval_type": "keyword_definition"
                    }
                )

                retrieved_documents.insert(0, doc)

    # --------------------------------------
    # D. RETURN FINAL RESULTS
    # --------------------------------------

    return retrieved_documents[:top_k]


# ==========================================
# 6. TEST SEARCH INDEPENDENTLY
# ==========================================

if __name__ == "__main__":

    question = input(
        "\nAsk an IP-related question: "
    )

    results = search_documents(
        question,
        top_k=5
    )

    print("\n========== SEARCH RESULTS ==========")

    if not results:

        print("No relevant documents found.")

    for index, doc in enumerate(results, start=1):

        print(f"\nRESULT {index}")

        print(
            "Source:",
            doc.metadata.get("source")
        )

        print(
            "Page:",
            doc.metadata.get("page")
        )

        print(
            "Retrieval type:",
            doc.metadata.get("retrieval_type")
        )

        print(
            "Distance:",
            doc.metadata.get("distance")
        )

        print(
            "Content:",
            doc.page_content[:700]
        )

        print("-" * 60)
