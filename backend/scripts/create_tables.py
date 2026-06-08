from sqlmodel import SQLModel
from database import engine
from models import *

print("Creating database tables...")

SQLModel.metadata.create_all(engine)

print("Tables created successfully.")