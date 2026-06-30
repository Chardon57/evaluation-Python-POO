from src.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Integer

class CollectiveCourse(Base):
    __tablename__= "collective_course"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String, nullable=False)
    coach:Mapped[str] = mapped_column(String,nullable=False)
    capacity: Mapped[int] = mapped_column(nullable=False, default=1)
    registered_count: Mapped[int] = mapped_column(nullable=False, default=0)
    price: Mapped[int] = mapped_column(nullable=False)