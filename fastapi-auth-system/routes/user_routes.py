from fastapi import APIRouter, Depends
from services.user_service import create_user_logic,get_users,get_user_by_id,update_user_by_id,delete_user_by_id,analyze_results_by_id
from auth.security import get_current_user
router = APIRouter()


@router.get("/users")
async def get_all_users(current_user: str = Depends(get_current_user)):
    return get_users()

@router.get("/users/{user_id}")
async def get_user_by_id_route(user_id:str,current_user: str = Depends(get_current_user)):
    return get_user_by_id(user_id)

@router.put("/users/{user_id}")
async def update_user(user_id:str,name:str,email:str,username:str,password:str):
    return update_user_by_id(user_id,name,email,username,password)

@router.delete("/users/{user_id}")
async def delete_user(user_id:str):
    return delete_user_by_id(user_id)

@router.get("/analyze-results/{user_id}")
async def analyze_results(user_id:str,current_user: str = Depends(get_current_user)):
    return analyze_results_by_id(user_id)