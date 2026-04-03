from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext
from typing import List, Optional
from datetime import datetime, timedelta
from sqlalchemy import func

pwd_context = None  # Simplified for demo

def verify_password(plain_password, hashed_password):
    return plain_password == hashed_password

def get_password_hash(password):
    return password  # Plain text for demo

def get_user(db: Session, user_id: int):
    return db.query(models.User).filter(models.User.id == user_id).first()

def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()

def get_users(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.User).offset(skip).limit(limit).all()

def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = get_password_hash(user.password)
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        role=user.role,
        is_active=user.is_active
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def update_user(db: Session, user_id: int, user_update):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        for key, value in user_update.dict(exclude_unset=True).items():
            if key == "password":
                setattr(db_user, "hashed_password", get_password_hash(value))
            else:
                setattr(db_user, key, value)
        db.commit()
        db.refresh(db_user)
    return db_user

def delete_user(db: Session, user_id: int):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db.delete(db_user)
        db.commit()
    return db_user

def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def get_records(db: Session, user_id: Optional[int] = None, skip: int = 0, limit: int = 100, type_filter: Optional[str] = None, category_filter: Optional[str] = None, date_from: Optional[datetime] = None, date_to: Optional[datetime] = None, search: Optional[str] = None):
    query = db.query(models.FinancialRecord).filter(models.FinancialRecord.is_deleted == False)
    if user_id:
        query = query.filter(models.FinancialRecord.user_id == user_id)
    if type_filter:
        query = query.filter(models.FinancialRecord.type == type_filter)
    if category_filter:
        query = query.filter(models.FinancialRecord.category.ilike(f"%{category_filter}%"))
    if date_from:
        query = query.filter(models.FinancialRecord.date >= date_from)
    if date_to:
        query = query.filter(models.FinancialRecord.date <= date_to)
    # Search across category and notes
    if search:
        query = query.filter(
            (models.FinancialRecord.category.ilike(f"%{search}%")) |
            (models.FinancialRecord.notes.ilike(f"%{search}%"))
        )
    return query.offset(skip).limit(limit).all()

def create_record(db: Session, record: schemas.FinancialRecordCreate, user_id: int):
    # Create a dict without user_id and add it separately
    record_dict = record.dict()
    record_dict.pop('user_id', None)
    record_dict['user_id'] = user_id
    db_record = models.FinancialRecord(**record_dict)
    db.add(db_record)
    db.commit()
    db.refresh(db_record)
    return db_record

def get_record(db: Session, record_id: int):
    return db.query(models.FinancialRecord).filter(
        (models.FinancialRecord.id == record_id) &
        (models.FinancialRecord.is_deleted == False)
    ).first()

def update_record(db: Session, record_id: int, record_update: schemas.FinancialRecordUpdate):
    db_record = db.query(models.FinancialRecord).filter(
        (models.FinancialRecord.id == record_id) &
        (models.FinancialRecord.is_deleted == False)
    ).first()
    if db_record:
        for key, value in record_update.dict(exclude_unset=True).items():
            setattr(db_record, key, value)
        db.commit()
        db.refresh(db_record)
    return db_record

def delete_record(db: Session, record_id: int):
    db_record = db.query(models.FinancialRecord).filter(
        (models.FinancialRecord.id == record_id) &
        (models.FinancialRecord.is_deleted == False)
    ).first()
    if db_record:
        db_record.is_deleted = True
        db_record.deleted_at = datetime.utcnow()
        db.commit()
        db.refresh(db_record)
    return db_record

# Dashboard summaries
def get_total_income(db: Session, user_id: Optional[int] = None):
    query = db.query(func.sum(models.FinancialRecord.amount)).filter(
        (models.FinancialRecord.type == "income") &
        (models.FinancialRecord.is_deleted == False)
    )
    if user_id:
        query = query.filter(models.FinancialRecord.user_id == user_id)
    return query.scalar() or 0

def get_total_expenses(db: Session, user_id: Optional[int] = None):
    query = db.query(func.sum(models.FinancialRecord.amount)).filter(
        (models.FinancialRecord.type == "expense") &
        (models.FinancialRecord.is_deleted == False)
    )
    if user_id:
        query = query.filter(models.FinancialRecord.user_id == user_id)
    return query.scalar() or 0

def get_net_balance(db: Session, user_id: Optional[int] = None):
    income = get_total_income(db, user_id)
    expenses = get_total_expenses(db, user_id)
    return income - expenses

def get_category_totals(db: Session, user_id: Optional[int] = None):
    query = db.query(models.FinancialRecord.category, func.sum(models.FinancialRecord.amount)).filter(
        models.FinancialRecord.is_deleted == False
    ).group_by(models.FinancialRecord.category)
    if user_id:
        query = query.filter(models.FinancialRecord.user_id == user_id)
    return query.all()

def get_recent_activity(db: Session, user_id: Optional[int] = None, limit: int = 10):
    query = db.query(models.FinancialRecord).filter(
        models.FinancialRecord.is_deleted == False
    ).order_by(models.FinancialRecord.date.desc())
    if user_id:
        query = query.filter(models.FinancialRecord.user_id == user_id)
    return query.limit(limit).all()