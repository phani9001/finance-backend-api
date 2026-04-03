from app.database import SessionLocal
from app import crud, schemas, models

db = SessionLocal()

# Check if users already exist
users_to_create = [
    ("admin", "admin@example.com", "adminpass", "admin"),
    ("viewer", "viewer@example.com", "viewerpass", "viewer"),
    ("analyst", "analyst@example.com", "analystpass", "analyst"),
]

for username, email, password, role in users_to_create:
    existing_user = db.query(models.User).filter(models.User.username == username).first()
    if not existing_user:
        user = schemas.UserCreate(
            username=username,
            email=email,
            password=password,
            role=schemas.RoleEnum[role],
            is_active=True
        )
        crud.create_user(db, user)
        print(f"Created user: {username}")
    else:
        print(f"User {username} already exists")

db.close()

print("Database initialization complete")