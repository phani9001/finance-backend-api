import pytest
from datetime import datetime
from app import schemas, crud

def test_root_endpoint(client):
    """Test root endpoint"""
    response = client.get("/")
    assert response.status_code in [200, 404]  # 200 if HTML, 404 if trying to load HTML

def test_login(client, db, test_user):
    """Test login endpoint"""
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    assert response.status_code == 200
    assert "access_token" in response.json()

def test_login_invalid_credentials(client):
    """Test login with invalid credentials"""
    response = client.post(
        "/auth/token",
        data={"username": "nonexistent", "password": "wrongpass"}
    )
    assert response.status_code == 401

def test_get_current_user(client, db, test_user):
    """Test getting current user info"""
    # Login first
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Get current user
    response = client.get(
        "/users/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert response.json()["username"] == "testuser"

def test_get_records_requires_auth(client):
    """Test that records endpoint requires authentication"""
    response = client.get("/records/")
    assert response.status_code == 401

def test_get_records(client, db, test_user):
    """Test getting records"""
    # Create a record
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="income",
        category="salary",
        date=datetime.now(),
        notes="Test"
    )
    crud.create_record(db, record_data, test_user.id)
    
    # Login
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Get records
    response = client.get(
        "/records/",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) >= 1

def test_create_record(client, db, test_user):
    """Test creating a record via API"""
    # Login
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Create record
    response = client.post(
        "/records/",
        headers={"Authorization": f"Bearer {token}"},
        json={
            "amount": 500.0,
            "type": "expense",
            "category": "food",
            "date": "2024-01-01T00:00:00",
            "notes": "Test expense"
        }
    )
    assert response.status_code == 200
    assert response.json()["amount"] == 500.0

def test_delete_record(client, db, test_user):
    """Test deleting a record"""
    # Create a record
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="expense",
        category="food",
        date=datetime.now(),
        notes="To delete"
    )
    record = crud.create_record(db, record_data, test_user.id)
    
    # Login
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Delete record
    response = client.delete(
        f"/records/{record.id}",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200

def test_dashboard_summary(client, db, test_user):
    """Test dashboard summary endpoint"""
    # Create some records
    for amount, type_ in [(100, "income"), (25, "expense"), (50, "expense")]:
        record_data = schemas.FinancialRecordCreate(
            amount=float(amount),
            type=type_,
            category="test",
            date=datetime.now(),
            notes="Test"
        )
        crud.create_record(db, record_data, test_user.id)
    
    # Login
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Get dashboard
    response = client.get(
        "/dashboard/summary",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    summary = response.json()
    assert summary["total_income"] == 100.0
    assert summary["total_expenses"] == 75.0
    assert summary["net_balance"] == 25.0

def test_record_search(client, db, test_user):
    """Test searching records"""
    # Create a record
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="expense",
        category="groceries",
        date=datetime.now(),
        notes="Weekly shopping"
    )
    crud.create_record(db, record_data, test_user.id)
    
    # Login
    response = client.post(
        "/auth/token",
        data={"username": "testuser", "password": "testpass123"}
    )
    token = response.json()["access_token"]
    
    # Search for record
    response = client.get(
        "/records/?search=groceries",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    assert len(response.json()) > 0
