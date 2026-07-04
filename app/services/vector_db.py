import chromadb
import uuid


# Persistent ChromaDB client
client = chromadb.PersistentClient(
    path="./chroma_db"
)


# Create or get vector collection
collection = client.get_or_create_collection(
    name="documind_documents",
    metadata={
        "hnsw:space": "cosine"
    }
)


def store_embeddings(chunks, embeddings, filename):
    """
    Store document chunks, embeddings and filename in ChromaDB.
    """

    ids = [
        str(uuid.uuid4())
        for _ in chunks
    ]

    metadatas = [
        {
            "filename": filename,
            "chunk_index": index
        }
        for index in range(len(chunks))
    ]

    collection.add(
        ids=ids,
        documents=chunks,
        embeddings=embeddings,
        metadatas=metadatas
    )


def search(query_embedding, n_results=5):
    """
    Retrieve the most relevant document chunks.
    """

    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=n_results,
        include=[
            "documents",
            "metadatas",
            "distances"
        ]
    )

    return results