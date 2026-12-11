from datetime import timedelta, datetime, timezone
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, Response, Cookie
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from starlette import status
from models import Users
import bcrypt
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from jose import jwt, JWTError
from jose.exceptions import ExpiredSignatureError
from db import get_db
from schemas import Token, CreateUserRequest
from config import SECRET_KEY, ALGORITHM
import re
from log import pylog


auth = APIRouter(
	prefix='/auth',
	tags=['auth']
)

oauth2_bearer = OAuth2PasswordBearer(tokenUrl='auth/token', auto_error=False)

db_dependency = Annotated[Session, Depends(get_db)]

@auth.post("/", status_code=status.HTTP_201_CREATED)
def create_user(db: db_dependency, create_user_request: CreateUserRequest):
	create_user_request.username = create_user_request.username.lower() # convert username to lowercase 
	pas = re.compile(r'[a-zA-Z0-9()$%_/.-]+')
	usr = re.compile(r'[a-z0-9_.]+')
	
	if len(create_user_request.username) < 3 or len(create_user_request.username) > 15:
		pylog.info("User tried to create a username with an invalid number of characters: %r.", len(create_user_request.username))
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Username must be between 3-15 characters')
	if not usr.fullmatch(create_user_request.username):
		pylog.info("User tried to create a username with invalid characters: %r.", create_user_request.username)
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Username must contain only letters, numbers, underscore and period.')
	existing_user = db.query(Users).filter(Users.username == create_user_request.username).first()
	if existing_user is not None:
		pylog.info("User tried to create a username that already exists: %r.", create_user_request.username)
		raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User already exists')
		
	if not pas.fullmatch(create_user_request.password):
		pylog.info("User tried to create a password with invalid characters.")
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Password must contain only letters, numbers and special characters ().$%_/-')
	if len(create_user_request.password) < 8 or len(create_user_request.password) > 24:
		pylog.info("User tried to create a password with an invalid number of characters.")
		raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Passwords must be between 8-24 characters')
	check_password_strength(create_user_request.password)
	
	create_user_model = Users(
		username=create_user_request.username,
		hashed_password=bcrypt.hashpw(create_user_request.password.encode("utf-8"), bcrypt.gensalt())
	)
	try:
		db.add(create_user_model)
		db.commit()
		pylog.info("Created a new user: %r.", create_user_request.username)
	except IntegrityError:
		db.rollback()
		pylog.warning("User tried to create a username that already exists: %r (Race condition).", create_user_request.username)
		raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail='User already exists')
	
@auth.post("/token", response_model=Token)
def login_for_access_token(
	form_data: Annotated[OAuth2PasswordRequestForm, Depends()], 
	db: db_dependency,
	response: Response,
):
	user = authenticate_user(form_data.username.lower(), form_data.password, db)
	if not user:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='wrong username or password.')
	token = create_access_token(user.username, user.id, timedelta(minutes=20))
	
	response.set_cookie(
			"access_token",
			token,
			max_age=20 * 60,
			httponly=True,
			samesite="lax",
		)
	pylog.info("User %r logged in.", user.username)
	return {'access_token': token, 'token_type': 'bearer'}
	
@auth.post("/logout", status_code=status.HTTP_200_OK)
def logout(response: Response, user: user_dependency_or_none):
	if user:
		pylog.info("User %r logged out.", user["username"])
	else:
		pylog.info("Logout without valid session.")
	response.delete_cookie("access_token")
	return {"detail": "logged out"}
	
	
def authenticate_user(username: str, password: str, db):
	pw = password.encode("utf-8")
	if len(pw) > 72:
		pylog.info("The user entered a password that was too long.")
		return False
	user = db.query(Users).filter(Users.username == username).first()
	if not user:
		pylog.info("User has entered the wrong username.")
		return False
	if not bcrypt.checkpw(password.encode("utf-8"), user.hashed_password):
		pylog.warning("User: %r has entered the wrong password.", username)
		return False
	return user

def create_access_token(username: str, user_id: int, expires_delta: timedelta):
	encode = {'sub': username, 'id': user_id}
	expires = datetime.now(timezone.utc) + expires_delta
	encode.update({'exp': expires})
	pylog.info("Created a new access token for user: %r", username)
	return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

async def get_current_user(
	header_token: Annotated[str | None, Depends(oauth2_bearer)], 
	access_token: Annotated[str | None, Cookie()] = None,
):
	token = header_token or access_token
	if token is None:
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='not authenticated.')
	try:
		payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
		username: str = payload.get('sub')
		user_id: int = payload.get('id')
		if username is None or user_id is None:
			pylog.warning("Token is missing required claims.")
			raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate user.')
		return {'username': username, 'id': user_id}
	except ExpiredSignatureError:
		pylog.info("Expired token rejected.")
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate user.')
	except JWTError:
		pylog.warning("Invalid token rejected.")
		raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail='could not validate user.')
		
async def get_current_user_or_none(
	header_token: Annotated[str | None, Depends(oauth2_bearer)], 
	access_token: Annotated[str | None, Cookie()] = None,
):
	try:
		user = await get_current_user(header_token, access_token)
	except HTTPException:
		return None
	return user
	
user_dependency_or_none = Annotated[dict | None, Depends(get_current_user_or_none)]
	
def check_password_strength(password):
	error = HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail='Password must contain at least one uppercase and lowercase letter, number and special character.')
	upper = 0
	lower = 0
	number = 0
	special = 0
	
	for char in password:
		if char.isdigit(): 
			number += 1
			continue
		if char.isalpha():
			if char.upper() == char: upper += 1
			else: lower += 1
		else: special += 1
	if not (upper and lower and number and special):
		pylog.info("User tried to create a weak password.")
		raise error