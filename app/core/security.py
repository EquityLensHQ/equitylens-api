import bcrypt

from datetime import datetime, timedelta, timezone
from jose import jwt 

SECRET_KEY = "super-secret-key-change-this" # later move to env 
ALGORITHM = "HS256" 
ACCESS_TOKEN_EXPIRE_MINUTES = 60

def create_access_token(data: dict):
    to_encode = data.copy() 

    expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    
    to_encode.update({"exp": expire}) 

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    ) 

def hash_password(password: str) -> str:
    return bcrypt.hashpw(
        password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")


def verify_password(password: str, hashed: str) -> bool:
    return bcrypt.checkpw(
        password.encode("utf-8"),
        hashed.encode("utf-8")
    )