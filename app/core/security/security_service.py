from app.schemas.schemas import RegisterRequest
from sqlalchemy.orm import Session
from app.db.models.models import User
from sqlalchemy import func
from datetime import datetime, timedelta
from passlib.context import CryptContext
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
import jwt
from app.db.session.database_connection import get_db
from typing import Optional
from fastapi import HTTPException,Depends

pwd_context = CryptContext(schemes=['bcrypt'],deprecated = "auto")
SECRET_KEY = "sdnsjdn4343be4343434u8hbhfbdkmmrbhb"
ALGORITHM = "HS256"
TOKEN_EXPIRES = 30
outh2_scheme = OAuth2PasswordBearer(tokenUrl = "/login")

def user_registration(user_reg_request:RegisterRequest ,db:Session ):
    hashed_password = get_hashed_pwd(user_reg_request.password)
    max_user_id = db.query(func.max(User.user_id)).scalar()

    if max_user_id:
        next_num = int(max_user_id[3:]) + 1  
    else:
        next_num = 1

    new_user_id = f"USR{next_num:03d}"
    user_data = User(
        user_id = new_user_id,
        first_name = user_reg_request.first_name,
        last_name = user_reg_request.last_name,
        email = user_reg_request.email,
        phone_number = user_reg_request.number,
        created_on = datetime.utcnow(),
        password = hashed_password
    )
    db.add(user_data)
    db.commit()
    return "Successfully Registered....."


def get_hashed_pwd(password:str):
    print(password)
    print(type(password))
    print(len(password))
    hashed_password = pwd_context.hash(password)
    print("hashed pwd",hashed_password)
    return hashed_password

def verify_pwd(password:str, hashed_password)->bool:
    return pwd_context.verify(password,hashed_password)


def create_access_token(data:dict,expires_delta = Optional[int]):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes = TOKEN_EXPIRES)
    to_encode.update({"exp":expire})
    encode_jwt = jwt.encode(to_encode,SECRET_KEY,algorithm = ALGORITHM)
    print(encode_jwt)
    return encode_jwt

def verify_token(token:str):
    try:
        payload = jwt.decode(token,SECRET_KEY,algorithms = [ALGORITHM])
        email = payload.get("sub")
        if email is None:
            raise HTTPException(

            status_code = 401,
            detail = "Could not verify the credentials"
            )
        return payload
    except jwt.PyJWTError:
        raise HTTPException(
        
            status_code = 401,
            detail = "Could not verify the credentials"
        )

def get_current_user(
    token: str = Depends(outh2_scheme),
    db: Session = Depends(get_db)
):

    payload = verify_token(token)

    email = payload["sub"]

    user = (
        db.query(User)
        .filter(User.email == email)
        .first()
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user