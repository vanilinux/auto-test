import requests
import pytest

def test_get():
    response = requests.get("https://jsonplaceholder.typicode.com/users/1")
    assert response.status_code == 200

    data = response.json()
    assert 'id' in data
    assert 'name' in data
    assert 'email' in data
    assert 'username' in data

    assert data['id'] == 1
    assert '@' in data['email']


def test_post():
    new_user = {
        "name": "John Doe",
        "username": "johndoe",
        "email": "john@example.com"
    }
    
    response = requests.post("https://jsonplaceholder.typicode.com/users", json=new_user)

    assert response.status_code == 201
    data = response.json()
    assert 'id' in data
        
    assert data['id'] == 11


def test_put():
    update_user = {
        "name": "Jane Doe",
        "username": "janedoe",
        "email": "jane@example.com"
    }
    response = requests.put("https://jsonplaceholder.typicode.com/users/1", json=update_user)
    
    assert response.status_code == 200
        
    data = response.json()
    assert data['name'] == update_user['name']
    assert data['username'] == update_user['username']