# DocuMind AI

DocuMind AI is an AI-powered document question-answering system developed using FastAPI and Retrieval-Augmented Generation (RAG).

The system allows users to upload PDF documents and ask questions based on the uploaded document content. Relevant document information is retrieved using semantic similarity search and passed to a local Large Language Model for generating context-aware answers.

## Project Objective

The objective of DocuMind AI is to provide an intelligent system that allows users to interact with documents using natural language questions.

Instead of manually searching through large PDF documents, users can upload a document and directly ask questions about its content.

## Features

- User Registration
- User Login
- Password Hashing
- JWT Authentication
- PDF Document Upload
- PDF Text Extraction
- Text Chunking
- Vector Embedding Generation
- Persistent Vector Storage
- Semantic Similarity Search
- Retrieval-Augmented Generation
- Document-Based Question Answering
- Local LLM Integration

## Technologies Used

### Backend

- Python
- FastAPI
- Uvicorn

### Database

- SQLite
- SQLAlchemy

### Authentication

- JWT
- Passlib
- Bcrypt

### Document Processing

- PyPDF2

### AI and Machine Learning

- Sentence Transformers
- all-MiniLM-L6-v2
- Vector Embeddings
- Semantic Search

### Vector Database

- ChromaDB

### Large Language Model

- Llama 3
- Ollama

## System Architecture

User
|
v
FastAPI REST API
|
v
PDF Upload
|
v
PDF Text Extraction
|
v
Text Chunking
|
v
Sentence Transformer
|
v
Vector Embeddings
|
v
ChromaDB
|
v
Semantic Similarity Search
|
v
Relevant Document Context
|
v
Llama 3 through Ollama
|
v
Document-Based Answer

## RAG Pipeline

DocuMind AI uses Retrieval-Augmented Generation.

The uploaded PDF is converted into text and divided into smaller chunks.

Each text chunk is converted into a numerical vector embedding using the Sentence Transformer model.

The embeddings and document chunks are stored in ChromaDB.

When a user asks a question, the question is converted into an embedding.

ChromaDB performs semantic similarity search and retrieves the most relevant document chunks.

The retrieved chunks are provided as context to the Llama 3 model through Ollama.

The language model generates an answer based on the retrieved document context.

## Project Structure

DocuMind_AI/
|
|-- app/
|   |
|   |-- auth/
|   |-- repository/
|   |-- routers/
|   |   |-- home.py
|   |   |-- users.py
|   |   |-- documents.py
|   |   |-- chat.py
|   |
|   |-- services/
|   |   |-- pdf_service.py
|   |   |-- chunk_service.py
|   |   |-- embedding_service.py
|   |   |-- vector_db.py
|   |   |-- llm_service.py
|   |
|   |-- utils/
|   |-- config.py
|   |-- database.py
|   |-- main.py
|   |-- models.py
|   |-- schemas.py
|
|-- uploads/
|-- chroma_db/
|-- .env
|-- README.md
|-- requirements.txt

## Installation

Create a virtual environment.

Windows:

python -m venv venv

Activate the virtual environment:

venv\Scripts\activate

Install dependencies:

pip install -r requirements.txt

## Ollama Setup

Install Ollama and download the Llama 3 model.

ollama pull llama3

Check installed models:

ollama list

## Run the Application

Run the FastAPI server:

uvicorn app.main:app --reload

Open Swagger UI:

http://127.0.0.1:8000/docs

## Application Workflow

1. Register a user.
2. Login to the application.
3. Upload a PDF document.
4. The document text is extracted.
5. The text is divided into chunks.
6. Vector embeddings are generated.
7. Embeddings are stored in ChromaDB.
8. The user asks a question.
9. Relevant document chunks are retrieved.
10. Llama 3 generates a document-based answer.

## Future Enhancements

- Web-based frontend interface
- Multiple document management
- Document-specific filtering
- Conversation memory
- Chat history
- Role-based access control
- Cloud deployment
- Docker containerization
- Advanced reranking techniques

## Conclusion

DocuMind AI demonstrates the implementation of Retrieval-Augmented Generation for intelligent document question answering.

The project combines FastAPI, Sentence Transformers, ChromaDB, and Llama 3 to retrieve relevant document information and generate context-aware answers.