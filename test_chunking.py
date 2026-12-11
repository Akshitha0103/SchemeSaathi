
from src.ingestion.document_loader import load_document
from src.ingestion.text_splitter import split_document

# Step 1: Load the PDF
file_path = "data/raw/central/central_post_matric_scholarship.pdf"

text = load_document(file_path)

print("Document loaded successfully!")
print("Original characters:", len(text))


# Step 2: Split the extracted text
chunks = split_document(text)

print("\nChunking completed!")
print("Total chunks:", len(chunks))


# Step 3: Display the first chunk
print("\nFirst chunk:")
print(chunks[0])


# Step 4: Display chunk sizes
for i, chunk in enumerate(chunks):
    print(f"Chunk {i + 1}: {len(chunk)} characters")
