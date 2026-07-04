from sentence_transformers import SentenceTransformer

# Load embedding model only once
model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")


def generate_embeddings(chunks: list[str]):
    """
    Convert text chunks into vector embeddings.
    """

    embeddings = model.encode(chunks)

    return embeddings.tolist()

def generate_query_embedding(question: str):

    embedding = model.encode(question)

    return embedding.tolist()