import pytest
from app import schemas, crud

def test_create_user(db):
    """Test creating a new user"""
    user_data = schemas.UserCreate(
        username="newuser",
        email="newuser@example.com",
        password="newpass123",
        role=schemas.RoleEnum.viewer,
        is_active=True
    )
    user = crud.create_user(db, user_data)
    assert user.username == "newuser"
    assert user.email == "newuser@example.com"
    assert user.role == schemas.RoleEnum.viewer
    assert user.is_active == True

def test_get_user_by_username(db, test_user):
    """Test retrieving user by username"""
    user = crud.get_user_by_username(db, "testuser")
    assert user is not None
    assert user.username == "testuser"
    assert user.email == "test@example.com"

def test_authenticate_user(db, test_user):
    """Test user authentication"""
    user = crud.authenticate_user(db, "testuser", "testpass123")
    assert user is not None
    assert user.username == "testuser"

def test_authenticate_user_invalid_password(db, test_user):
    """Test authentication with invalid password"""
    user = crud.authenticate_user(db, "testuser", "wrongpass")
    assert user is False

def test_get_users(db, test_user):
    """Test retrieving list of users"""
    users = crud.get_users(db, skip=0, limit=10)
    assert len(users) >= 1
    assert any(u.username == "testuser" for u in users)
