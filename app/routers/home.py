from fastapi import APIRouter

router=APIRouter()

@router.get("/")
def home():
    return{
        "message":"Welcome to DocuMind AI"
    }

@router.get("/about")
def about():
    return{
        "project":"DocuMind AI",
        "version":"1.0.0"
    }

@router.get("/health")
def health():
    return{
        "status":"Server is Running"
    }
