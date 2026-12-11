
from src.retrieval.vector_store import load_vector_store


def retrieve_documents(query, k=4, government=None, max_distance=None):

    vector_store = load_vector_store()

    search_filter = None

    if government:
        search_filter = {"government": government}

    results = vector_store.similarity_search_with_score(
        query,
        k=k,
        filter=search_filter
    )

    retrieved_documents = []

    for document, distance in results:

        # Apply a distance threshold only when one is configured.
        if max_distance is not None and distance > max_distance:
            continue

        retrieved_documents.append({
            "content": document.page_content,
            "metadata": document.metadata,
            "distance": float(distance)
        })

    return retrieved_documents
