import psycopg
from psycopg.types.json import Jsonb
from fastapi import FastAPI

DATABASE_URL = "postgresql://postgres:devpass@localhost:5432/hookrelay"
TARGET_URL = "http://127.0.0.1:8001/hook"

app = FastAPI()


@app.post("/events", status_code=202)
def receive_event(payload: dict):
    with  psycopg.connect(DATABASE_URL) as conn:
        row = conn.execute(
        "INSERT INTO events (payload, target_url) VALUES (%s, %s) RETURNING id",
        (Jsonb(payload),"TARGET_URL" ),
        ).fetchone()

    return {"id": str(row[0]), "status": "pending"}