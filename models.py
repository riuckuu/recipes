from sqlalchemy.orm import Mapped, mapped_column
from database import Base


class Recipe(Base):
    __tablename__ = "recipes"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str]
    portions: Mapped[int]
