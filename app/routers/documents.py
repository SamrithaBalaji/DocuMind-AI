from fastapi import APIRouter, UploadFile, File
import os
import shutil

from app.services.pdf_service import extract_text
from app.services.chunk_service import split_text
from app.services.embedding_service import generate_embeddings
from app.services.vector_db import store_embeddings

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
def upload_document(file: UploadFile = File(...)):
    # Create uploads folder
    upload_path = "uploads"
    os.makedirs(upload_path, exist_ok=True)

    # Save uploaded PDF
    file_path = os.path.join(upload_path, file.filename)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Extract text from PDF
    text = extract_text(file_path)

    # Split text into chunks
    chunks = split_text(text)

    # Generate embeddings
    embeddings = generate_embeddings(chunks)

    # Store embeddings in ChromaDB
    store_embeddings(
    chunks,
    embeddings,
    file.filename
)

    # Return response
    return {
        "filename": file.filename,
        "message": "Document Indexed Successfully",
        "characters": len(text),
        "chunks": len(chunks),
        "embeddings": len(embeddings)
    }