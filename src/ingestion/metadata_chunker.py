
from langchain_text_splitters import RecursiveCharacterTextSplitter


def create_chunks(documents):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150
    )

    all_chunks = []

    for document in documents:

        text = document["content"]

        metadata = document["metadata"]

        chunks = splitter.split_text(text)

        for chunk in chunks:

            chunk_record = {
                "content": chunk,
                "metadata": metadata.copy()
            }

            all_chunks.append(chunk_record)

    return all_chunks
