
from app.database import get_connection

with get_connection() as conn:
    with conn.cursor() as cur:
        cur.execute("SELECT '[1,2,3]'::vector;")
        result = cur.fetchone()

        print("Vector registration successful!")
        print("Result:", result[0])
