
from src.retrieval.retriever import retrieve_documents


query = "What are the eligibility requirements for this scholarship?"

results = retrieve_documents(query, k=3)


print("User Query:", query)

print("\nRetrieved Documents:")

for i, result in enumerate(results, start=1):

    print(f"\n--- Result {i} ---")

    print("Content:")
    print(result["content"])

    print("\nMetadata:")
    print(result["metadata"])
