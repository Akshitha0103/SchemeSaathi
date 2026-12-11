
from src.ingestion.document_loader import load_pdf_with_metadata
from src.ingestion.metadata_chunker import create_chunks
from src.retrieval.vector_store import create_vector_store


# Step 1: Load the scholarship PDF
file_path = "data/raw/central/central_post_matric_scholarship.pdf"

documents = load_pdf_with_metadata(file_path)


# Step 2: Create chunks with metadata
chunks = create_chunks(documents)


# Step 3: Create ChromaDB
vector_store = create_vector_store(chunks)

print("Vector database created successfully!")


# Step 4: Search using a question
query = "What are the eligibility requirements?"

results = vector_store.similarity_search(
    query,
    k=3
)


# Step 5: Display results
print("\nRelevant results:\n")

for i, result in enumerate(results, start=1):

    print(f"\nResult {i}")
    print("Content:", result.page_content)
    print("Metadata:", result.metadata)
