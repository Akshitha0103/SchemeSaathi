from src.ingestion.document_loader import load_document

file_path = "data/raw/central/central_post_matric_scholarship.pdf"

content = load_document(file_path)

print("Document loaded successfully!")
print("Total characters:", len(content))

print("\nExtracted content:")
print(content[:3000])