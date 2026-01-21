from sqlmodel import SQLModel
from app.db.database import engine

def init_db() -> None:
    SQLModel.metadata.create_all(engine)
