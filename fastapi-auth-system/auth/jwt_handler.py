from jose import jwt
from datetime import datetime, timedelta,timezone
from services.user_service import user_data
from auth.hashing import verify_password
import os

SECRET_KEY = "super-secret-key-change-me"
ALGORITHM = "HS256"
token_expire_minutes = 10

def create_access_token(data:dict):
    to_encode = data.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=token_expire_minutes)
    to_encode.update({"exp":expire})

    return jwt.encode(to_encode,SECRET_KEY,algorithm = ALGORITHM)