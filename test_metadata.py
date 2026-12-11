
from src.ingestion.document_loader import load_pdf_with_metadata
from src.ingestion.metadata_chunker import create_chunks

file_path = "data/raw/central/central_post_matric_scholarship.pdf"

# Step 1: Extract pages with metadata
documents = load_pdf_with_metadata(file_path)

print("Total pages extracted:", len(documents))

# Step 2: Create metadata-aware chunks
chunks = create_chunks(documents)

print("Total chunks:", len(chunks))

# Step 3: Display the first chunk
print("\nFIRST CHUNK:")
print(chunks[0]["content"])

# Step 4: Display its metadata
print("\nMETADATA:")
print(chunks[0]["metadata"])
