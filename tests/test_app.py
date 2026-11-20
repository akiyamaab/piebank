from fastapi.testclient import TestClient

from app import app

client = TestClient(app)

def test_homepage_not_authorized():
	response = client.get("/", follow_redirects=False)
	assert response.status_code == 303