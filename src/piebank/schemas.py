from pydantic import BaseModel, StrictInt

class CreateUserRequest(BaseModel):
	username: str
	password: str
	
class Token(BaseModel):
	access_token: str
	token_type: str
	
class TransferRequest(BaseModel):
	recipient_username: str
	amount: StrictInt