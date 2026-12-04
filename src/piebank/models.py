from db import Base
from datetime import datetime, timezone
from sqlalchemy import Column, Integer, String, DateTime, func
from config import INITIAL_BALANCE


class Users(Base):
	__tablename__ = "users"
	
	id = Column(Integer, primary_key=True, index=True)
	username = Column(String, unique=True)
	hashed_password = Column(String)
	balance = Column(Integer, default=INITIAL_BALANCE, nullable=False)
	
class Transactions(Base):
	__tablename__ = "transactions"
	
	id = Column(Integer, primary_key=True, index=True)
	sender_username = Column(String)
	recipient_username = Column(String)
	amount = Column(Integer, nullable=False)
	created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=True)