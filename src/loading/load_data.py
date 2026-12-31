import json

from sqlalchemy import text

from src.loading.db_connection import get_engine


def load_data(valid, rejected):
    columns = list(valid.columns)
    column_names = ", ".join(columns)
    placeholders = ", ".join(f":{column}" for column in columns)
    updates = ", ".join(
        f"{column} = EXCLUDED.{column}" for column in columns if column != "event_id"
    )

    # The database needs None (NULL) instead of pandas NaN.
    valid_rows = valid.astype(object).where(valid.notna(), None).to_dict("records")
    rejected_rows = [
        {"event_id": row["event_id"], "reason": row["reason"], "record": json.dumps(row)}
        for row in json.loads(rejected.to_json(orient="records", date_format="iso"))
    ]

    # One transaction: if any step fails, nothing is saved.
    with get_engine().begin() as connection:
        connection.execute(text("TRUNCATE stg_earthquakes"))
        if valid_rows:
            connection.execute(
                text(f"INSERT INTO stg_earthquakes ({column_names}) VALUES ({placeholders})"),
                valid_rows,
            )

        connection.execute(text(f"""
            INSERT INTO earthquake_history ({column_names})
            SELECT {column_names} FROM stg_earthquakes
            ON CONFLICT (event_id, updated_at) DO NOTHING
        """))

        new_count = connection.execute(text("""
            SELECT count(*) FROM stg_earthquakes s
            WHERE NOT EXISTS (SELECT 1 FROM earthquakes e WHERE e.event_id = s.event_id)
        """)).scalar_one()

        changed_count = connection.execute(text(f"""
            INSERT INTO earthquakes ({column_names})
            SELECT {column_names} FROM stg_earthquakes
            ON CONFLICT (event_id) DO UPDATE SET {updates}
            WHERE EXCLUDED.updated_at > earthquakes.updated_at
        """)).rowcount

        if rejected_rows:
            connection.execute(
                text("""
                    INSERT INTO rejected_records (event_id, reason, record)
                    VALUES (:event_id, :reason, CAST(:record AS JSONB))
                """),
                rejected_rows,
            )

    print(
        f"New: {new_count}, Updated: {changed_count - new_count}, "
        f"Rejected: {len(rejected_rows)}"
    )
