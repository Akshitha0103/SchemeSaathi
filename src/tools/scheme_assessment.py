
from src.retrieval.retriever import retrieve_documents
from src.tools.eligibility import evaluate_eligibility


def assess_scheme(user_question, user_profile, scheme_criteria):

    # Step 1: Retrieve relevant information from the PDF
    documents = retrieve_documents(
        query=user_question,
        k=4
    )

    if not documents:
        return {
            "status": "insufficient_document_evidence",
            "message": "No relevant information was found in the available documents.",
            "eligibility": None,
            "sources": []
        }

    # Step 2: Run the deterministic Python eligibility checker
    eligibility_result = evaluate_eligibility(
        user_profile,
        scheme_criteria
    )

    # Step 3: Collect source references
    sources = []

    for document in documents:
        metadata = document["metadata"]

        source = {
            "document": metadata.get("source", "Unknown"),
            "page": metadata.get("page", "Unknown")
        }

        if source not in sources:
            sources.append(source)

    # Step 4: Return the combined result
    return {
        "status": "assessment_completed",
        "eligibility": eligibility_result,
        "retrieved_documents": documents,
        "sources": sources
    }
