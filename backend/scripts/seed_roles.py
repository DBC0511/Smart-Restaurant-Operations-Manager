from sqlmodel import Session, select
from database import engine
from models import Roles

role_names = [
    "admin",
    "manager",
    "wait_staff",
    "kitchen_staff",
    "cashier"
]

with Session(engine) as session:
    for role_name in role_names:
        existing = session.exec(
            select(Roles).where(Roles.name == role_name)
        ).first()

        if not existing:
            session.add(Roles(name=role_name))

    session.commit()

print("Roles created successfully")