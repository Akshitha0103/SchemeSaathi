
from langchain_huggingface import HuggingFaceEmbeddings


# Initialize the embedding model
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"},
    encode_kwargs={"normalize_embeddings": True}
)


# Convert document chunks into vectors
def generate_embeddings(text_chunks):

    vectors = embedding_model.embed_documents(text_chunks)

    return vectors


# Convert user query into a vector
def generate_query_embedding(query):

    vector = embedding_model.embed_query(query)

    return vector
