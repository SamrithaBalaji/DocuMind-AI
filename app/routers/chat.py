from fastapi import APIRouter, HTTPException

from app.schemas import ChatRequest, ChatResponse
from app.services.embedding_service import generate_query_embedding
from app.services.vector_db import search
from app.services.llm_service import ask_llm


router = APIRouter(
    prefix="/chat",
    tags=["Chat"]
)


@router.post(
    "/",
    response_model=ChatResponse,
    summary="Ask Questions from Uploaded Documents"
)
def chat(request: ChatRequest):

    # Generate question embedding
    query_embedding = generate_query_embedding(
        request.question
    )

    # Retrieve relevant chunks
    results = search(
        query_embedding,
        n_results=5
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    # Check whether documents exist
    if not documents:
        raise HTTPException(
            status_code=404,
            detail="No document content found"
        )

    # Build proper RAG context
    context_parts = []

    for document, metadata, distance in zip(
        documents,
        metadatas,
        distances
    ):
        context_parts.append(
            f"""
Source: {metadata['filename']}
Similarity Distance: {distance}

Content:
{document}
"""
        )

    context = "\n\n---\n\n".join(context_parts)

    # Send retrieved context to Llama 3
    answer = ask_llm(
        context=context,
        question=request.question
    )

    return {
        "answer": answer
    }