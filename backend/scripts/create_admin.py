from sqlmodel import Session, select
from database import engine
from models import Users, Roles
from security import hash_password

with Session(engine) as session:

    admin_role = session.exec(
        select(Roles).where(Roles.name == "admin")
    ).first()

    if not admin_role:
        raise Exception("Admin role not found")

    existing = session.exec(
        select(Users).where(Users.email == "admin@example.com")
    ).first()

    if existing:
        print("Admin user already exists")
    else:
        admin = Users(
            name="Admin User",
            ph_no="9999999999",
            email="admin@example.com",
            password=hash_password("admin123"),
            role_id=admin_role.id,
        )

        session.add(admin)
        session.commit()

        print("Admin user created successfully")