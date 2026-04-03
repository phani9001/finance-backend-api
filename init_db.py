from app.database import SessionLocal
from app import crud, schemas

db = SessionLocal()

# Create admin user
admin_user = schemas.UserCreate(
    username="admin",
    email="admin@example.com",
    password="adminpass",
    role=schemas.RoleEnum.admin,
    is_active=True
)

crud.create_user(db, admin_user)

# Create a viewer
viewer_user = schemas.UserCreate(
    username="viewer",
    email="viewer@example.com",
    password="viewerpass",
    role=schemas.RoleEnum.viewer,
    is_active=True
)

crud.create_user(db, viewer_user)

# Create analyst
analyst_user = schemas.UserCreate(
    username="analyst",
    email="analyst@example.com",
    password="analystpass",
    role=schemas.RoleEnum.analyst,
    is_active=True
)

crud.create_user(db, analyst_user)

db.close()

print("Initial users created")