from app.database import get_connection
from pathlib import Path

schema_path = Path("app/schema.sql")
schema = schema_path.read_text(encoding="utf-8")

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute(schema)

print("Document chunks table created successfully!")