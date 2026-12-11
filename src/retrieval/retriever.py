
# from src.retrieval.vector_store import load_vector_store


# def retrieve_documents(query, k=3):

#     # Load the existing vector database
#     vector_store = load_vector_store()

#     # Search for relevant document chunks
#     results = vector_store.similarity_search(
#         query,
#         k=k
#     )

#     retrieved_documents = []

#     for document in results:

#         retrieved_documents.append({
#             "content": document.page_content,
#             "metadata": document.metadata
#         })

#     return retrieved_documents




from src.retrieval.vector_store import load_vector_store


def retrieve_documents(query, k=3, government=None):

    vector_store = load_vector_store()

    search_filter = None

    if government:
        search_filter = {
            "government": government
        }

    results = vector_store.similarity_search(
        query,
        k=k,
        filter=search_filter
    )

    retrieved_documents = []

    for document in results:

        retrieved_documents.append({
            "content": document.page_content,
            "metadata": document.metadata
        })

    return retrieved_documents
