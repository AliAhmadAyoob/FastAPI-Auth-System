from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from auth.hashing import verify_password
from services.user_service import create_user_logic,user_data
from auth.jwt_handler import create_access_token,SECRET_KEY,ALGORITHM
from auth.security import get_current_user

router = APIRouter()
@router.post("/user")
async def create_user(name:str,email:str,username:str,password:str,text:str):
    return create_user_logic(name,email,username,password,text)

@router.post("/login")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    for user in user_data:
        if user['username'] == form_data.username and verify_password(form_data.password,user['password']):
            token = create_access_token({"sub":form_data.username})
            return {"access_token":token,"token_type":"bearer"}
    return {"message":"Invalid username or password"}

@router.get("/protected")
async def protected_route(current_user: str = Depends(get_current_user)):
    return {"message": f"Hello, {current_user}! This is a protected route."}