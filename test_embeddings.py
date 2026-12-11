
from src.ingestion.document_loader import load_pdf_with_metadata
from src.ingestion.metadata_chunker import create_chunks
from src.retrieval.embeddings import (
    generate_embeddings,
    generate_query_embedding
)

# Step 1: Load the PDF
file_path = "data/raw/central/central_post_matric_scholarship.pdf"

documents = load_pdf_with_metadata(file_path)

# Step 2: Generate chunks
chunks = create_chunks(documents)

# Extract text from chunks
texts = [chunk["content"] for chunk in chunks]

# Step 3: Generate document embeddings
vectors = generate_embeddings(texts)

print("Total chunks:", len(texts))
print("Total vectors:", len(vectors))

# Step 4: Display first vector
print("\nFirst vector:")
print(vectors[0])

print("\nVector dimensions:")
print(len(vectors[0]))

# Step 5: Generate a query embedding
query = "What are the scholarship eligibility requirements?"

query_vector = generate_query_embedding(query)

print("\nQuery vector dimensions:")
print(len(query_vector))
