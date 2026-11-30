from fastapi import FastAPI, status, Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import models
from db import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
import auth
from models import Users
from auth import get_current_user, get_current_user_or_none
from db import get_db 
from schemas import TransferRequest
from pathlib import Path
from config import BASE_DIR

app = FastAPI()
app.include_router(auth.auth)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
public = Jinja2Templates(directory=BASE_DIR / "public")

models.Base.metadata.create_all(bind=engine)

		
db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
user_dependency_or_none = Annotated[dict | None, Depends(get_current_user_or_none)]


@app.get("/", status_code=status.HTTP_200_OK)
async def user(user: user_dependency_or_none, db: db_dependency, request: Request):
	if user is None:
		return RedirectResponse(url="/login", status_code=303)
	a_user = db.query(Users).filter(Users.username == user["username"]).first()
	cent = a_user.balance
	euro = cent / 100
	
	return public.TemplateResponse(request, "home.html", context={"euro": f"{euro:.2f}", "username": user["username"]})

@app.post("/transfer")
async def transfer(user: user_dependency, db: db_dependency, request: TransferRequest):
	user["username"] = user["username"].lower()
	request.recipient_username = request.recipient_username.lower()
	if request.amount <= 0:
		raise HTTPException(status_code=400, detail='Amount must be greater than 0')
	if request.recipient_username == user["username"]:
		raise HTTPException(status_code=409, detail='You cannot send money to yourself')
	recipient = db.query(Users).filter(Users.username == request.recipient_username).first()
	if recipient is None:
		raise HTTPException(status_code=404, detail='User not found')
	sender = db.query(Users).filter(Users.username == user["username"]).first()
	if sender is None:
		raise HTTPException(status_code=401, detail='Could not validate user')
	if sender.balance < request.amount:
		raise HTTPException(status_code=400, detail='You don’t have enough money')
		
	sender.balance -= request.amount
	recipient.balance += request.amount
	
	db.commit()
	
	return {"new balance": sender.balance}

@app.get("/balance")
async def balance(user: user_dependency, db: db_dependency):
	a_user = db.query(Users).filter(Users.username == user["username"]).first()
	return {"balance": a_user.balance, "username": a_user.username}

@app.get("/login", include_in_schema=False)
async def login(request: Request):
	return public.TemplateResponse(request, "login.html")

@app.get("/register", include_in_schema=False)
async def register(request: Request):
	return public.TemplateResponse(request, "register.html")