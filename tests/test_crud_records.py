import pytest
from datetime import datetime
from app import schemas, crud

def test_create_record(db, test_user):
    """Test creating a financial record"""
    record_data = schemas.FinancialRecordCreate(
        amount=1000.0,
        type="income",
        category="salary",
        date=datetime.now(),
        notes="Monthly salary"
    )
    record = crud.create_record(db, record_data, test_user.id)
    assert record.amount == 1000.0
    assert record.type == "income"
    assert record.category == "salary"
    assert record.user_id == test_user.id
    assert record.is_deleted == False

def test_get_record(db, test_user):
    """Test retrieving a record"""
    record_data = schemas.FinancialRecordCreate(
        amount=500.0,
        type="expense",
        category="food",
        date=datetime.now(),
        notes="Lunch"
    )
    created_record = crud.create_record(db, record_data, test_user.id)
    
    retrieved_record = crud.get_record(db, created_record.id)
    assert retrieved_record is not None
    assert retrieved_record.id == created_record.id
    assert retrieved_record.amount == 500.0

def test_get_records_with_filters(db, test_user):
    """Test getting records with filters"""
    # Create multiple records
    for i in range(3):
        record_data = schemas.FinancialRecordCreate(
            amount=100.0 * (i + 1),
            type="income" if i % 2 == 0 else "expense",
            category="test",
            date=datetime.now(),
            notes=f"Record {i}"
        )
        crud.create_record(db, record_data, test_user.id)
    
    # Test getting all records
    records = crud.get_records(db, user_id=test_user.id)
    assert len(records) == 3
    
    # Test filtering by type
    income_records = crud.get_records(db, user_id=test_user.id, type_filter="income")
    assert all(r.type == "income" for r in income_records)

def test_get_records_with_search(db, test_user):
    """Test searching records"""
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="expense",
        category="groceries",
        date=datetime.now(),
        notes="Weekly shopping"
    )
    crud.create_record(db, record_data, test_user.id)
    
    # Search by category
    results = crud.get_records(db, user_id=test_user.id, search="groceries")
    assert len(results) > 0
    
    # Search by notes
    results = crud.get_records(db, user_id=test_user.id, search="shopping")
    assert len(results) > 0

def test_update_record(db, test_user):
    """Test updating a record"""
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="expense",
        category="food",
        date=datetime.now(),
        notes="Original"
    )
    created_record = crud.create_record(db, record_data, test_user.id)
    
    # Update the record
    update_data = schemas.FinancialRecordUpdate(amount=150.0, notes="Updated")
    updated_record = crud.update_record(db, created_record.id, update_data)
    
    assert updated_record.amount == 150.0
    assert updated_record.notes == "Updated"

def test_soft_delete_record(db, test_user):
    """Test soft delete functionality"""
    record_data = schemas.FinancialRecordCreate(
        amount=100.0,
        type="expense",
        category="food",
        date=datetime.now(),
        notes="To be deleted"
    )
    created_record = crud.create_record(db, record_data, test_user.id)
    
    # Delete the record
    deleted_record = crud.delete_record(db, created_record.id)
    assert deleted_record.is_deleted == True
    assert deleted_record.deleted_at is not None
    
    # Verify it's not returned in get_record
    record = crud.get_record(db, created_record.id)
    assert record is None
    
    # Verify it's not in get_records
    records = crud.get_records(db, user_id=test_user.id)
    assert not any(r.id == created_record.id for r in records)

def test_get_total_income(db, test_user):
    """Test getting total income"""
    # Create income records
    for amount in [100, 200, 300]:
        record_data = schemas.FinancialRecordCreate(
            amount=float(amount),
            type="income",
            category="salary",
            date=datetime.now(),
            notes=f"Income {amount}"
        )
        crud.create_record(db, record_data, test_user.id)
    
    total_income = crud.get_total_income(db, test_user.id)
    assert total_income == 600.0

def test_get_total_expenses(db, test_user):
    """Test getting total expenses"""
    # Create expense records
    for amount in [50, 75, 100]:
        record_data = schemas.FinancialRecordCreate(
            amount=float(amount),
            type="expense",
            category="food",
            date=datetime.now(),
            notes=f"Expense {amount}"
        )
        crud.create_record(db, record_data, test_user.id)
    
    total_expenses = crud.get_total_expenses(db, test_user.id)
    assert total_expenses == 225.0

def test_get_category_totals(db, test_user):
    """Test getting category totals"""
    categories = {"food": 100, "transport": 50, "entertainment": 75}
    
    for category, amount in categories.items():
        record_data = schemas.FinancialRecordCreate(
            amount=float(amount),
            type="expense",
            category=category,
            date=datetime.now(),
            notes=f"{category} expense"
        )
        crud.create_record(db, record_data, test_user.id)
    
    totals = crud.get_category_totals(db, test_user.id)
    assert len(totals) >= 3

def test_pagination(db, test_user):
    """Test pagination in get_records"""
    # Create 25 records
    for i in range(25):
        record_data = schemas.FinancialRecordCreate(
            amount=float(i + 1),
            type="income" if i % 2 == 0 else "expense",
            category=f"cat{i % 5}",
            date=datetime.now(),
            notes=f"Record {i}"
        )
        crud.create_record(db, record_data, test_user.id)
    
    # Test pagination
    page1 = crud.get_records(db, user_id=test_user.id, skip=0, limit=10)
    page2 = crud.get_records(db, user_id=test_user.id, skip=10, limit=10)
    page3 = crud.get_records(db, user_id=test_user.id, skip=20, limit=10)
    
    assert len(page1) == 10
    assert len(page2) == 10
    assert len(page3) == 5
    assert page1[0].id != page2[0].id
