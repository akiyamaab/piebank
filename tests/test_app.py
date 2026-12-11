#cd ..
#uv run pytest
from config import INITIAL_BALANCE


#––––––––––––––––––––––––––––––––––––––––––––––––––––––


# –– Pages ––

def test_homepage_not_authorized(client):
	response = client.get("/", follow_redirects=False)
	assert response.status_code == 303	
	
def test_login_page(client):
	response = client.get("/login")
	assert response.status_code == 200
	
def test_register_page(client):
	response = client.get("/register")
	assert response.status_code == 200
	
def test_homepage_authorized(client):
	register_and_login(client, correct_username, strong_password)
	response = client.get("/")
	assert response.status_code == 200
	

# –– Auth ––

def test_register_new_user(client):
	assert register(client, correct_username, strong_password).status_code == 201

def test_login_user(client):
	assert register(client, correct_username, strong_password).status_code == 201
	assert login(client, correct_username, strong_password).status_code == 200


# –– Username ––
	
def test_prohibited_characters_in_username(client):
	assert register(client, "українською", strong_password).status_code == 400
	assert register(client, "with space", strong_password).status_code == 400
	assert register(client, "@k!y@m@", strong_password).status_code == 400

def test_register_invalid_length_username(client):
	assert register(client, "12", strong_password).status_code == 400
	assert register(client, "1234567890123456", strong_password).status_code == 400
	
def test_register_username_exists(client):
	assert register(client, correct_username, strong_password).status_code == 201
	assert register(client, correct_username, strong_password).status_code == 409
	
def test_login_invalid_username(client):
	assert register(client, correct_username, strong_password).status_code == 201
	assert login(client, "invalid_username", strong_password).status_code == 401
	

# –– Password ––
	
def test_register_invalid_length_password(client):
	assert register(client, correct_username, "_h0rtpw").status_code == 400
	assert register(client, correct_username, "Very-looooooo0ng-password").status_code == 400

def test_login_too_long_password(client):
	assert register(client, correct_username, strong_password).status_code == 201
	assert login(client, correct_username, "a" * 100).status_code == 401

def test_register_weak_password(client):
	assert register(client, correct_username, "password").status_code == 400
	assert register(client, correct_username, "Password").status_code == 400
	assert register(client, correct_username, "Password_").status_code == 400
	assert register(client, correct_username, "password1").status_code == 400
	assert register(client, correct_username, "12132_-_11").status_code == 400

def test_prohibited_characters_in_password(client):
	assert register(client, correct_username, "українською").status_code == 400
	assert register(client, correct_username, "with space").status_code == 400
	assert register(client, correct_username, "/о@k!y@m@/").status_code == 400
	
def test_login_wrong_password(client):
	assert register(client, correct_username, strong_password).status_code == 201
	assert login(client, correct_username, "wrong_password").status_code == 401


# –– Transactions and Balance ––
	
def test_balance_not_authorized(client):
	response = client.get('/balance')
	assert response.status_code == 401
	
def test_balance_authorized(client):
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	response = client.get('/balance')
	assert response.status_code == 200

def test_initial_balance(client):
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	response = client.get('/balance')
	assert response.status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	
def test_normal_transaction(client):
	send_amount = INITIAL_BALANCE - 1
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", send_amount).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE - send_amount
	assert login(client, "test_user", strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE + send_amount
	
def test_not_enough_money(client):
	send_amount = INITIAL_BALANCE + 1
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", send_amount).status_code == 400
	assert get_balance(client) == INITIAL_BALANCE
	
def test_send_non_int_amount(client):
	send_amount = 0.1
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", send_amount).status_code == 422
	assert get_balance(client) == INITIAL_BALANCE
	send_amount = "abc"
	assert send_money(client, "test_user", send_amount).status_code == 422
	assert get_balance(client) == INITIAL_BALANCE
	
def test_send_invalid_amount(client):
	send_amount = 0
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", send_amount).status_code == 400
	assert get_balance(client) == INITIAL_BALANCE
	send_amount = -1
	assert send_money(client, "test_user", send_amount).status_code == 400
	assert get_balance(client) == INITIAL_BALANCE
	
def test_send_too_large_amount(client):
	send_amount = 10**20
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert send_money(client, "test_user", send_amount).status_code == 400
	assert get_balance(client) == INITIAL_BALANCE
		
def test_send_not_authorized(client):
	assert send_money(client, "test_user", 1).status_code == 401
	
def test_send_self(client):
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert send_money(client, correct_username, 1).status_code == 409
	
def test_send_boolean(client):
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert send_money(client, "test_user", True).status_code == 422
	
def test_send_all_balance(client):
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", INITIAL_BALANCE).status_code == 200
	assert get_balance(client) == 0
	assert login(client, "test_user", strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE * 2
	
def test_send_to_non_existent_user(client):
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert get_balance(client) == INITIAL_BALANCE
	assert send_money(client, "test_user", INITIAL_BALANCE).status_code == 404
	
def test_check_transaction_history(client):
	assert register(client, "test_user", strong_password).status_code == 201
	assert register_and_login(client, correct_username, strong_password).status_code == 200
	assert send_money(client, "test_user", INITIAL_BALANCE).status_code == 200
	response = client.get('/transactions/sent')
	assert response.status_code == 200
	data = response.json()
	assert len(data) == 1
	entry = data[0]
	assert entry["sender_username"] == correct_username
	assert entry["recipient_username"] == "test_user"
	assert entry["amount"] == INITIAL_BALANCE
	response = client.get('/transactions/received')
	assert response.status_code == 200
	data = response.json()
	assert len(data) == 0
	assert login(client, "test_user", strong_password).status_code == 200
	response = client.get('/transactions/sent')
	assert response.status_code == 200
	data = response.json()
	assert len(data) == 0
	response = client.get('/transactions/received')
	assert response.status_code == 200
	data = response.json()
	assert len(data) == 1
	entry = data[0]
	assert entry["sender_username"] == correct_username
	assert entry["recipient_username"] == "test_user"
	assert entry["amount"] == INITIAL_BALANCE
	
	
	
# –– Additional ––

strong_password = "Cevtex-ryspub-doscu5"
correct_username = "aki.yama_1"

def register(client, username, password):
	return client.post("/auth/", json={"username": username, "password": password})

def login(client, username, password):
	return client.post("/auth/token", data={"username": username, "password": password})

def send_money(client, recipient_username, amount):
	return client.post("/transfer", json={"recipient_username": recipient_username, "amount": amount})

def get_balance(client):
	response = client.get('/balance')
	if response.status_code == 200:
		response = response.json()
		return response["balance"]

def register_and_login(client, username, password):
	register(client, username, password)
	return login(client, username, password)