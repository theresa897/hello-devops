from app import app

def test_home_page():
	client = app.test_clients()
	response = client.get("/")
	assert response.status_code == 200
	assert b"Hello DevOps" in response.data
