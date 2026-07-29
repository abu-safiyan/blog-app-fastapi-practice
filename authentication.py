from fastapi import Depends, HTTPException
from datetime import datetime, timezone, timedelta
from jose import jwt, JWTError
from bcrypt import hashpw, gensalt, checkpw
from fastapi.security import OAuth2PasswordBearer


SECRET_KEY = 'mysecretkey'
TOKEN_EXPIRY_MINUTES = 30
ALGORITHM = 'HS256'

oauth2_schema = OAuth2PasswordBearer('login')

def create_token(data:dict):
    to_encode = data.copy()
    expiry = datetime.now(timezone.utc) + timedelta(minutes=TOKEN_EXPIRY_MINUTES)
    to_encode.update({'exp':expiry})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def verify_token(token:str=Depends(oauth2_schema)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError:
        raise HTTPException(401, detail='Invalid Token')

def hash_password(plain_password:str) -> str:
    return hashpw(plain_password.encode(), gensalt()).decode()

def verify_password(plain_password:str, hashed_password:str):
    return checkpw(plain_password.encode(), hashed_password.encode())
