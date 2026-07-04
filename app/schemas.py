from pydantic import BaseModel, EmailStr, Field

class UserRegister(BaseModel):
    name: str = Field(..., min_length=3, max_length=50)
    email: EmailStr
    password: str = Field(..., min_length=6)

class UserResponse(BaseModel):
    name:str
    email:EmailStr

class UserDisplay(BaseModel):
    id: int
    name:str
    email: EmailStr

    class Config:
        from_attributes = True 

class UserLogin(BaseModel):
    email: EmailStr
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class ChatRequest(BaseModel):
    question: str


class ChatResponse(BaseModel):
    answer: str