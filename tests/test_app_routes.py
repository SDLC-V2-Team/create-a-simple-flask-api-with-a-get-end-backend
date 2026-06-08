import pytest
import flask
from app.routes import home, health

@pytest.fixture
def app():
    app = flask.Flask(__name__)
    app.add_url_rule('/', view_func=home)
    app.add_url_rule('/health', view_func=health)
    return app

@pytest.fixture
def client(app):
    return app.test_client()

def test_home_returns_hello_world(client):
    response = client.get('/')
    assert response.status_code == 200
    assert response.data.decode() == 'Hello World'

def test_health_returns_200(client):
    response = client.get('/health')
    assert response.status_code == 200
    assert response.data == b''

def test_home_post_method_not_allowed(client):
    response = client.post('/')
    assert response.status_code == 405

def test_health_post_method_not_allowed(client):
    response = client.post('/health')
    assert response.status_code == 405

def test_health_head_returns_200(client):
    response = client.head('/health')
    assert response.status_code == 200
    assert response.data == b''