from fastapi import APIRouter 

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

@router.post("/register")
def register(): 
    return {"message": "register endpoint"}

@router.post("/login")
def login(): 
    return {"message": "login endpoint"}

