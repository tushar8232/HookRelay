import psycopg

DATABASE_URL = "postgresql://postgres:devpass@localhost:5432/hookrelay"

with psycopg.connect(DATABASE_URL) as conn:
    row = conn.execute("SELECT COUNT(*) FROM events").fetchone()
    print("Events saved:", row[0])