import pytest
from flask import Flask
from run import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_app_is_flask_instance():
    """Verify that app is a Flask application instance."""
    assert isinstance(app, Flask)

def test_homepage_returns_hello_world(client):
    """GET / returns 200 and contains 'Hello World'."""
    response = client.get('/')
    assert response.status_code == 200
    assert b'Hello World' in response.data

def test_health_endpoint_returns_200(client):
    """GET /health returns 200 status code."""
    response = client.get('/health')
    assert response.status_code == 200

def test_nonexistent_route_returns_404(client):
    """GET /nonexistent returns 404."""
    response = client.get('/nonexistent')
    assert response.status_code == 404

def test_post_to_root_returns_405(client):
    """POST to / returns 405 Method Not Allowed."""
    response = client.post('/')
    assert response.status_code == 405