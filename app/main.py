from fastapi import FastAPI
from app.database import engine
from app.models import Base
from app.routers import home, users, documents, chat

app=FastAPI(
    title="DocuMind AI",
    description="AI Powered Document Management System",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(home.router)
app.include_router(users.router)
app.include_router(documents.router)
app.include_router(chat.router)

