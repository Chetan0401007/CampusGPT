
import os
from pathlib import Path
import psycopg
from dotenv import load_dotenv
from pgvector.psycopg import register_vector

load_dotenv()

def get_connection():
    conn = psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

    register_vector(conn)

    return conn


def initialize_schema():
    """Create and upgrade the small application schema without touching chunks."""
    schema_path = Path(__file__).with_name("schema.sql")
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute(schema_path.read_text(encoding="utf-8"))
