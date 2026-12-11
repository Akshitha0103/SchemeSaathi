
from langchain_chroma import Chroma
from src.retrieval.embeddings import embedding_model


# Create or load the vector database
def create_vector_store(chunks):

    texts = [chunk["content"] for chunk in chunks]

    metadatas = [
        chunk["metadata"] for chunk in chunks
    ]

    vector_store = Chroma.from_texts(
        texts=texts,
        embedding=embedding_model,
        metadatas=metadatas,
        collection_name="schemesaathi",
        persist_directory="./vector_db"
    )

    return vector_store


# Load an existing vector database
def load_vector_store():

    vector_store = Chroma(
        collection_name="schemesaathi",
        embedding_function=embedding_model,
        persist_directory="./vector_db"
    )

    return vector_store
