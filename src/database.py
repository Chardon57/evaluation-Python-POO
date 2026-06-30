from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from src.constants import SQL_PATH

class Base(DeclarativeBase):
    pass

class Database:
    def __init__(self, url=SQL_PATH) -> None:
        self.engine = create_engine(url)
        self.SessionLocal = sessionmaker(bind=self.engine)

    def create_tables(self) -> None:
        Base.metadata.create_all(self.engine)

    def create_session(self):
        return self.SessionLocal()