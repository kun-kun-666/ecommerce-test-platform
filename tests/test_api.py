import pytest
import requests
from utils.api_client import APIClient

@pytest.fixture
def api_client(api_base_url):
    return APIClient(api_base_url)

@pytest.mark.api
def test_jsonplaceholder_get():
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status_code == 200
    assert response.json()["userId"] == 1
    assert response.json()["id"] == 1

@pytest.mark.api
def test_jsonplaceholder_post():
    payload = {"title": "Test Title", "body": "Test Body", "userId": 1}
    response = requests.post("https://jsonplaceholder.typicode.com/posts", json=payload)
    
    assert response.status_code == 201
    assert response.json()["title"] == "Test Title"
    assert response.json()["body"] == "Test Body"

@pytest.mark.api
def test_jsonplaceholder_put():
    payload = {"title": "Updated Title", "body": "Updated Body", "userId": 1}
    response = requests.put("https://jsonplaceholder.typicode.com/posts/1", json=payload)
    
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"
    assert response.json()["body"] == "Updated Body"

@pytest.mark.api
def test_jsonplaceholder_delete():
    response = requests.delete("https://jsonplaceholder.typicode.com/posts/1")
    assert response.status_code == 200

@pytest.mark.api
def test_jsonplaceholder_list():
    response = requests.get("https://jsonplaceholder.typicode.com/posts", params={"_limit": 5})
    
    assert response.status_code == 200
    assert len(response.json()) == 5