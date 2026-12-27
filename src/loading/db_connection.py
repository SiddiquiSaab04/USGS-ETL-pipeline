import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

load_dotenv()


def get_engine():
    db_url = URL.create(
        drivername="postgresql+psycopg",
        username=os.environ["DB_USER"],
        password=os.environ["DB_PASSWORD"],
        host=os.environ["DB_HOST"],
        port=int(os.environ["DB_PORT"]),
        database=os.environ["DB_NAME"],
    )
    return create_engine(db_url)


if __name__ == "__main__":
    with get_engine().connect() as connection:
        result = connection.execute(text("SELECT current_user, current_database()"))
        print("Connected:", result.one())