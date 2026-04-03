import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from fastapi.testclient import TestClient

from app.main import app
from app.database import Base, get_db
from app import crud, schemas

# Create an in-memory SQLite database for testing
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def db():
    Base.metadata.create_all(bind=engine)
    yield TestingSessionLocal()
    Base.metadata.drop_all(bind=engine)

@pytest.fixture
def client():
    return TestClient(app)

@pytest.fixture
def test_user(db):
    user_data = schemas.UserCreate(
        username="testuser",
        email="test@example.com",
        password="testpass123",
        role=schemas.RoleEnum.analyst,
        is_active=True
    )
    return crud.create_user(db, user_data)

@pytest.fixture
def test_admin(db):
    user_data = schemas.UserCreate(
        username="admin",
        email="admin@example.com",
        password="adminpass",
        role=schemas.RoleEnum.admin,
        is_active=True
    )
    return crud.create_user(db, user_data)
