from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from auth.jwt_handler import create_access_token,SECRET_KEY,ALGORITHM
from jose import JWTError, jwt
import os

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/login")

def get_current_user(token:str = Depends(oauth2_scheme)):

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")
        return username
    
    except JWTError as e:
        print(f"JWT Error: {e}") # This will tell you if it's 'Expired' or 'Invalid Signature'
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid token")