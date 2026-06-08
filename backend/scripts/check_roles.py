from sqlmodel import Session, select
from database import engine
from models import Roles

with Session(engine) as session:
    roles = session.exec(select(Roles)).all()

    print("Roles:")
    for role in roles:
        print(role.id, role.name)