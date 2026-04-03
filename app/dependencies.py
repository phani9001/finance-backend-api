from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
from . import crud, models, schemas
from .database import SessionLocal
from .auth import verify_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    token_data = verify_token(token, credentials_exception)
    user = crud.get_user_by_username(db, username=token_data.username)
    if user is None:
        raise credentials_exception
    return user

def get_current_active_user(current_user: models.User = Depends(get_current_user)):
    if not current_user.is_active:
        raise HTTPException(status_code=400, detail="Inactive user")
    return current_user

def check_role(required_role: str):
    def role_checker(current_user: models.User = Depends(get_current_active_user)):
        roles_hierarchy = {"viewer": 1, "analyst": 2, "admin": 3}
        if roles_hierarchy.get(current_user.role.value, 0) < roles_hierarchy.get(required_role, 0):
            raise HTTPException(status_code=403, detail="Not enough permissions")
        return current_user
    return role_checker

# Specific dependencies
viewer_or_above = check_role("viewer")
analyst_or_above = check_role("analyst")
admin_only = check_role("admin")