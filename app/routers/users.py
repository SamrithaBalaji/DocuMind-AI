from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.schemas import UserRegister, UserResponse, UserDisplay
from app.database import get_db
from app.models import User
from app.auth.hashing import hash_password
from app.schemas import UserLogin, Token
from app.auth.hashing import verify_password
from app.auth.jwt_handler import create_access_token

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# ==========================
# Register User
# ==========================
@router.post(
    "/register",
    response_model=UserResponse
)
def register_user(
    user: UserRegister,
    db: Session = Depends(get_db)
):

    # Create User Object
    new_user = User(
        name=user.name,
        email=user.email,
        password=hash_password(user.password)   # Password is hashed
    )

    # Save User
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ==========================
# Get All Users
# ==========================
@router.get(
    "/",
    response_model=list[UserDisplay]
)
def get_users(
    db: Session = Depends(get_db)
):

    users = db.query(User).all()

    return users

@router.post(
    "/login",
    response_model=Token
)
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    db_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not db_user:
        return {
            "access_token": "",
            "token_type": ""
        }

    if not verify_password(
        user.password,
        db_user.password
    ):
        return {
            "access_token": "",
            "token_type": ""
        }

    token = create_access_token(
        data={
            "sub": db_user.email
        }
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }