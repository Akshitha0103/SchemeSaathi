
from src.retrieval.vector_store import load_vector_store

# Load the previously created database
vector_store = load_vector_store()

# Search the database
query = "What documents are required for the scholarship?"

results = vector_store.similarity_search(query, k=3)

for result in results:
    print("\nContent:")
    print(result.page_content)

    print("\nSource:")
    print(result.metadata)
