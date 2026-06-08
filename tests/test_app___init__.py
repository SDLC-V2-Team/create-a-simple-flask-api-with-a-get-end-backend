import pytest
from app import create_app

@pytest.fixture
def app():
    application = create_app()
    application.config['TESTING'] = True
    return application

@pytest.fixture
def client(app):
    return app.test_client()

def test_create_app_returns_flask_app(app):
    from flask import Flask
    assert isinstance(app, Flask)

def test_index_route_returns_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hello World' in response.data

def test_health_route_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200
    # Check that it's empty body or whatever, but requirement is just status 200
    assert response.data == b'' or response.data == b'{}'  # optional; we can just assert status

def test_nonexistent_route_returns_404(client):
    response = client.get('/nonexistent')
    assert response.status_code == 404