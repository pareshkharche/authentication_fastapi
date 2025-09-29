# test_auth.py
import pytest
import os
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Set test database BEFORE importing app
os.environ["DATABASE_URL"] = "sqlite:///./test.db"

from main import app
from database import get_db, Base
from models import User

# Test database setup
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Override dependency
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture(scope="module")
def setup_database():
    # Create test database
    Base.metadata.create_all(bind=engine)
    yield
    # Clean up test database
    Base.metadata.drop_all(bind=engine)
    if os.path.exists("./test.db"):
        os.remove("./test.db")

def test_signup(setup_database):
    """Test user signup"""
    response = client.post(
        "/api/auth/signup",
        json={
            "username": "testuser",
            "email": "test@example.com",
            "password": "TestPass123",
            "full_name": "Test User"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"
    assert data["user"]["username"] == "testuser"
    assert data["user"]["email"] == "test@example.com"

def test_signup_duplicate_username(setup_database):
    """Test signup with duplicate username"""
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "username": "duplicate",
            "email": "first@example.com",
            "password": "TestPass123"
        }
    )
    
    # Second signup with same username
    response = client.post(
        "/api/auth/signup",
        json={
            "username": "duplicate",
            "email": "second@example.com",
            "password": "TestPass123"
        }
    )
    assert response.status_code == 400
    assert "Username already registered" in response.json()["detail"]

def test_login_success(setup_database):
    """Test successful login"""
    # First signup
    client.post(
        "/api/auth/signup",
        json={
            "username": "loginuser",
            "email": "login@example.com",
            "password": "TestPass123"
        }
    )
    
    # Then login
    response = client.post(
        "/api/auth/login",
        json={
            "username": "loginuser",
            "password": "TestPass123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["user"]["username"] == "loginuser"

def test_login_invalid_credentials(setup_database):
    """Test login with invalid credentials"""
    response = client.post(
        "/api/auth/login",
        json={
            "username": "nonexistent",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401
    assert "Incorrect username or password" in response.json()["detail"]

def test_protected_route_without_token():
    """Test accessing protected route without token"""
    response = client.get("/api/profile")
    assert response.status_code == 403

def test_protected_route_with_token(setup_database):
    """Test accessing protected route with valid token"""
    # Signup and get token
    signup_response = client.post(
        "/api/auth/signup",
        json={
            "username": "protecteduser",
            "email": "protected@example.com",
            "password": "TestPass123"
        }
    )
    token = signup_response.json()["access_token"]
    
    # Access protected route
    response = client.get(
        "/api/profile",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["username"] == "protecteduser"

def test_password_validation():
    """Test password validation"""
    response = client.post(
        "/api/auth/signup",
        json={
            "username": "weakpass",
            "email": "weak@example.com",
            "password": "weak"  # Too short, no uppercase, no digit
        }
    )
    assert response.status_code == 422

def test_admin_access(setup_database):
    """Test admin-only access"""
    # Create regular user
    signup_response = client.post(
        "/api/auth/signup",
        json={
            "username": "regularuser",
            "email": "regular@example.com",
            "password": "TestPass123"
        }
    )
    token = signup_response.json()["access_token"]
    
    # Try to access admin route
    response = client.get(
        "/api/admin/users",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 403
    assert "Manager or admin access required" in response.json()["detail"]

if __name__ == "__main__":
    pytest.main([__file__, "-v"])