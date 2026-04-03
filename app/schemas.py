from pydantic import BaseModel
from typing import Optional
from datetime import datetime
import enum

class RoleEnum(str, enum.Enum):
    viewer = "viewer"
    analyst = "analyst"
    admin = "admin"

class UserBase(BaseModel):
    username: str
    email: str
    role: RoleEnum = RoleEnum.viewer
    is_active: bool = True

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int

    class Config:
        from_attributes = True

class UserInDB(User):
    hashed_password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    username: Optional[str] = None

class FinancialRecordBase(BaseModel):
    amount: float
    type: str  # income or expense
    category: str
    date: datetime
    notes: Optional[str] = None

class FinancialRecordCreate(FinancialRecordBase):
    user_id: Optional[int] = None

class FinancialRecord(FinancialRecordBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

class FinancialRecordUpdate(BaseModel):
    amount: Optional[float] = None
    type: Optional[str] = None
    category: Optional[str] = None
    date: Optional[datetime] = None
    notes: Optional[str] = None