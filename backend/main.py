from fastapi import FastAPI
from backend.coordinator import run_pipeline


app = FastAPI()

@app.post("/ask")
def ask(payload: dict):
    try:
        query = payload["prompt"]
        result = run_pipeline(query)
        return result
    except Exception as e:
        print("ERROR:", e)
        return {"error": str(e)}
