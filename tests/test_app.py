import tempfile
from pathlib import Path

from app import create_app
from app.config import Config
from app.extensions import db

class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test"
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"

def test_app_starts():
    app = create_app(TestConfig)
    client = app.test_client()

    response = client.get("/")
    assert response.status_code == 302
    assert "/auth/login" in response.location

def test_login_page():
    app = create_app(TestConfig)
    client = app.test_client()

    response = client.get("/auth/login")
    assert response.status_code == 200
    assert b"Gest" in response.data
