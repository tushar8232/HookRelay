from fastapi import FastAPI 

app = FastAPI()

@app.get("/")
def home():
    return {"message": "receiver is running"}

@app.post("/hook")
def receive_hook(payload: dict):
    print(payload)
    return {"ok": True}
