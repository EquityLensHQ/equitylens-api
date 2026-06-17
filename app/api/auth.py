from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.db.database import get_db

from app.models.user import User 

from app.schemas.auth import RegisterRequest 

from app.core.security import hash_password

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
): 
    # Check for existing user with the same email
    existing_user = (db.query(User).filter(User.email == request.email).first())
    
    if existing_user: 
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    
    # Hash the password
    password_hash = hash_password(request.password)

    # Create a new user instance
    new_user = User(
        email=request.email,
        password_hash=password_hash
    )

    # Save the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    

    return {"message": "User registered successfully", "user_id": new_user.id}

@router.post("/login")
def login(): 
    return {"message": "login endpoint"}

