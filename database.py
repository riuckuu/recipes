import os
from sqlalchemy.orm import DeclarativeBase
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

load_dotenv()
url = os.getenv("DATABASE_URL")
engine = create_engine(url)


class Base(DeclarativeBase):
    pass


if __name__ == "__main__":
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print(result.scalar())
