
import json
import re
from pathlib import Path

# Input and output folders
input_folder = Path("data/extracted_text")
output_folder = Path("data/chunks")

output_folder.mkdir(parents=True, exist_ok=True)

all_chunks = []

# Chunk settings
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 150

# Read all extracted text files
for text_file in input_folder.glob("*.txt"):

    print(f"Processing: {text_file.name}")

    content = text_file.read_text(encoding="utf-8")

    # Separate document content by page
    pages = re.split(
        r"\n--- Page (\d+) ---\n",
        content
    )

    # Page numbers and page text alternate
    for i in range(1, len(pages), 2):

        page_number = int(pages[i])
        page_text = pages[i + 1].strip()

        start = 0

        while start < len(page_text):

            end = start + CHUNK_SIZE

            chunk_text = page_text[start:end].strip()

            if chunk_text:
                all_chunks.append({
                    "source": text_file.name,
                    "page": page_number,
                    "text": chunk_text
                })

            start += CHUNK_SIZE - CHUNK_OVERLAP

# Save all chunks as JSON
output_file = output_folder / "chunks.json"

with open(output_file, "w", encoding="utf-8") as file:
    json.dump(all_chunks, file, indent=4, ensure_ascii=False)

print(f"\nTotal chunks created: {len(all_chunks)}")
print(f"Saved to: {output_file}")
