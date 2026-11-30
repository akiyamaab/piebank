from db import Base
from sqlalchemy import Column, Integer, String
from config import INITIAL_BALANCE


class Users(Base):
	__tablename__ = "users"
	
	id = Column(Integer, primary_key=True, index=True)
	username = Column(String, unique=True)
	hashed_password = Column(String)
	balance = Column(Integer, default=INITIAL_BALANCE, nullable=False)