from db import Base
from sqlalchemy import Column, Integer, String


class Users(Base):
	__tablename__ = "users"
	
	id = Column(Integer, primary_key=True, index=True)
	username = Column(String, unique=True)
	hashed_password = Column(String)
	balance = Column(Integer, default=10000, nullable=False)