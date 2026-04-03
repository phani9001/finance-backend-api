from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from datetime import datetime
from ..dependencies import get_db, get_current_active_user, viewer_or_above, analyst_or_above, admin_only
from .. import crud, schemas, models

router = APIRouter()

def get_user_filter(current_user: models.User):
    if current_user.role.value == "admin":
        return None
    return current_user.id

@router.get("/", response_model=List[schemas.FinancialRecord])
def read_records(
    skip: int = 0,
    limit: int = 100,
    type_filter: str = Query(None, alias="type"),
    category: str = Query(None),
    search: str = Query(None, description="Search in category and notes"),
    date_from: datetime = Query(None),
    date_to: datetime = Query(None),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(viewer_or_above)
):
    user_id = get_user_filter(current_user)
    records = crud.get_records(
        db, 
        user_id=user_id, 
        skip=skip, 
        limit=limit, 
        type_filter=type_filter, 
        category_filter=category, 
        search=search,
        date_from=date_from, 
        date_to=date_to
    )
    return records

@router.post("/", response_model=schemas.FinancialRecord)
def create_record(record: schemas.FinancialRecordCreate, db: Session = Depends(get_db), current_user: models.User = Depends(analyst_or_above)):
    user_id = record.user_id if record.user_id and current_user.role.value == "admin" else current_user.id
    record_data = record.dict()
    record_data.pop('user_id', None)
    return crud.create_record(db, schemas.FinancialRecordCreate(**record_data), user_id)

@router.get("/{record_id}", response_model=schemas.FinancialRecord)
def read_record(record_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(viewer_or_above)):
    db_record = crud.get_record(db, record_id)
    if db_record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    user_id = get_user_filter(current_user)
    if user_id and db_record.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return db_record

@router.put("/{record_id}", response_model=schemas.FinancialRecord)
def update_record(record_id: int, record_update: schemas.FinancialRecordUpdate, db: Session = Depends(get_db), current_user: models.User = Depends(analyst_or_above)):
    db_record = crud.get_record(db, record_id)
    if db_record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    user_id = get_user_filter(current_user)
    if user_id and db_record.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    return crud.update_record(db, record_id, record_update)

@router.delete("/{record_id}")
def delete_record(record_id: int, db: Session = Depends(get_db), current_user: models.User = Depends(analyst_or_above)):
    db_record = crud.get_record(db, record_id)
    if db_record is None:
        raise HTTPException(status_code=404, detail="Record not found")
    user_id = get_user_filter(current_user)
    if user_id and db_record.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized")
    crud.delete_record(db, record_id)
    return {"detail": "Record deleted"}