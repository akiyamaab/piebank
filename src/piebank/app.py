from fastapi import FastAPI, status, Depends, HTTPException, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import models
from db import engine, SessionLocal
from typing import Annotated
from sqlalchemy.orm import Session
import auth
from models import Users, Transactions
from auth import get_current_user, get_current_user_or_none
from db import get_db 
from schemas import TransferRequest
from pathlib import Path
from config import BASE_DIR
from log import pylog
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
	pylog.info("Starting database...")
	models.Base.metadata.create_all(bind=engine)
	pylog.info("Database ready.")
	yield
	engine.dispose()
	
app = FastAPI(lifespan=lifespan)

app.include_router(auth.auth)

app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
public = Jinja2Templates(directory=BASE_DIR / "public")

		
db_dependency = Annotated[Session, Depends(get_db)]
user_dependency = Annotated[dict, Depends(get_current_user)]
user_dependency_or_none = Annotated[dict | None, Depends(get_current_user_or_none)]


@app.get("/", status_code=status.HTTP_200_OK)
async def user(user: user_dependency_or_none, db: db_dependency, request: Request):
	if user is None:
		pylog.info("An unauthorised user attempted to access '/', redirecting...")
		return RedirectResponse(url="/login", status_code=303)
	a_user = db.query(Users).filter(Users.username == user["username"]).first()
	if a_user is None:
		return RedirectResponse(url="/login", status_code=303)
	pylog.info("User: %r visited '/'.", user["username"])
	cent = a_user.balance
	euro = cent / 100
	
	return public.TemplateResponse(request, "home.html", context={"euro": f"{euro:.2f}", "username": user["username"]})

@app.post("/transfer")
async def transfer(user: user_dependency, db: db_dependency, request: TransferRequest):
	user["username"] = user["username"].lower()
	request.recipient_username = request.recipient_username.lower()
	
	if request.amount <= 0:
		pylog.warning("User: %r tried to send invalid amount %r to %r. Amount must be greater than 0.", user["username"], request.amount, request.recipient_username)
		raise HTTPException(status_code=400, detail='Amount must be greater than 0')
		
	if request.recipient_username == user["username"]:
		pylog.warning("User: %r tried to send money to themselves.", user["username"])
		raise HTTPException(status_code=409, detail='You cannot send money to yourself')
	
	recipient = db.query(Users).filter(Users.username == request.recipient_username).first()
	if recipient is None:
		pylog.warning("User: %r attempted to transfer to a non-existent user: %r.", user["username"], request.recipient_username)
		raise HTTPException(status_code=404, detail='User not found')
	
	sender = db.query(Users).filter(Users.username == user["username"]).first()
	if sender is None:
		pylog.warning("Could not validate user: %r.", user["username"])
		raise HTTPException(status_code=401, detail='Could not validate user')
		
	if sender.balance < request.amount:
		pylog.warning("User: %r tried to send more than they had.", user["username"])
		raise HTTPException(status_code=400, detail='You don’t have enough money')
		
	sender.balance -= request.amount
	recipient.balance += request.amount
	
	transaction = Transactions(
		sender_username=sender.username,
		recipient_username=recipient.username,
		amount=request.amount,
	)
	
	db.add(transaction)
	
	db.commit()
	pylog.info("User: %r sent € %s to User %r.", sender.username, request.amount / 100, recipient.username)
	return {"new balance": sender.balance}

@app.get("/balance")
async def balance(user: user_dependency, db: db_dependency):
	a_user = db.query(Users).filter(Users.username == user["username"]).first()
	if a_user is None:
		raise HTTPException(status_code=401, detail='User does not exist')
	pylog.debug("User: %r requested balance.", a_user.username)
	return {"balance": a_user.balance, "username": a_user.username}

@app.get("/transactions/sent")
async def transactions(user: user_dependency, db: db_dependency):
	transaction = db.query(Transactions).filter(Transactions.sender_username == user["username"]).all()
	pylog.debug("User: %r requested sent transaction list.", user["username"])
	return transaction

@app.get("/transactions/received")
async def transactions(user: user_dependency, db: db_dependency):
	transaction = db.query(Transactions).filter(Transactions.recipient_username == user["username"]).all()
	pylog.debug("User: %r requested received transaction list.", user["username"])
	return transaction

@app.get("/login", include_in_schema=False)
async def login(request: Request):
	return public.TemplateResponse(request, "login.html")

@app.get("/register", include_in_schema=False)
async def register(request: Request):
	return public.TemplateResponse(request, "register.html")