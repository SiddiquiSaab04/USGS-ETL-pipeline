from pathlib import Path

from src.loading.db_connection import get_engine

SQL_FILE = Path(__file__).with_name("create_table.sql")


def create_table_fn():
    sql = SQL_FILE.read_text(encoding="utf-8")
    with get_engine().begin() as connection:
        connection.exec_driver_sql(sql)
    print("Tables ready.")
