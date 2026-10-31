from datetime import timedelta, datetime
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from starlette import status
from db import SessionLocal
from models import Users
import bcrypt
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from db import get_db
from schemas import Token, CreateUserRequest
from dotenv import load_dotenv
import os

load_dotenv('.env')

auth = APIRouter(
	prefix='/auth',
	tags=['auth']
)

SECRET_KEY = os.getenv('SECRET_KEY')
ALGORITHM = 'HS256'

oauth2_bearer = OAuth2PasswordBearer(tokenUrl='auth/token')
	

db_dependency = Annotated[Session, Depends(get_db)]

@auth.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, create_user_request: CreateUserRequest):
	existing_user = db.query(Users).filter(Users.username == create_user_request.username).first()
	if existing_user is not None:
		raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User already exists')
	create_user_model = Users(
		username=create_user_request.username,
		hashed_password=bcrypt.hashpw(create_user_request.password.encode("utf-8"), bcrypt.gensalt())
	)
	db.add(create_user_model)
	db.commit()
	
@auth.post("/token", response_model=Token)
async def login_for_access_token(form_data: Annotated[OAuth2PasswordRequestForm, Depends()], db: db_dependency):
	user = authenticate_user(form_data.username, form_data.password, db)
	if user == False:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='wrong username or password.')
	token = create_access_token(user.username, user.id, timedelta(minutes=20))
	
	return {'access_token': token, 'token_type': 'bearer'}
	
	
def authenticate_user(username: str, password: str, db):
	user = db.query(Users).filter(Users.username == username).first()
	if not user:
		return False
	if not bcrypt.checkpw(password.encode("utf-8"), user.hashed_password):
		return False
	return user

def create_access_token(username: str, user_id: int, expires_delta: timedelta):
	encode = {'sub': username, 'id': user_id}
	expires = datetime.utcnow() + expires_delta
	encode.update({'exp': expires})
	return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
	try:
		payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
		username: str = payload.get('sub')
		user_id: int = payload.get('id')
		if username is None or user_id is None:
			raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate user.')
		return {'username': username, 'id': user_id}
	except JWTError:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate user.')