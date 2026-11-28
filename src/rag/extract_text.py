
import pymupdf
from pathlib import Path

# Location of our PDF documents
input_folder = Path("data/documents")

# Folder to save extracted text
output_folder = Path("data/extracted_text")
output_folder.mkdir(parents=True, exist_ok=True)

# Read all PDF files
for pdf_file in input_folder.glob("*.pdf"):

    print(f"Reading: {pdf_file.name}")

    document = pymupdf.open(pdf_file)

    extracted_text = ""

    # Extract text page by page
    for page_number, page in enumerate(document, start=1):

        text = page.get_text()

        extracted_text += (
            f"\n--- Page {page_number} ---\n"
            + text
        )

    # Save extracted text
    output_file = output_folder / (
        pdf_file.stem + ".txt"
    )

    output_file.write_text(
        extracted_text,
        encoding="utf-8"
    )

    print(f"Saved: {output_file}")

    document.close()

print("\nAll PDF documents processed!")
