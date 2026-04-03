from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..dependencies import get_db, get_current_active_user
from .. import crud, models

router = APIRouter()

@router.get("/summary")
def get_dashboard_summary(db: Session = Depends(get_db), current_user: models.User = Depends(get_current_active_user)):
    user_id = current_user.id if current_user.role.value != "admin" else None  # Admin sees all? But probably own, or specify.
    # For simplicity, each sees their own summary
    user_id = current_user.id
    total_income = crud.get_total_income(db, user_id)
    total_expenses = crud.get_total_expenses(db, user_id)
    net_balance = crud.get_net_balance(db, user_id)
    category_totals = crud.get_category_totals(db, user_id)
    recent_activity = crud.get_recent_activity(db, user_id, limit=5)
    return {
        "total_income": total_income,
        "total_expenses": total_expenses,
        "net_balance": net_balance,
        "category_totals": [{"category": cat, "total": total} for cat, total in category_totals],
        "recent_activity": recent_activity
    }