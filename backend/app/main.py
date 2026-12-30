from fastapi import FastAPI

app = FastAPI(title="SehatDesk")

@app.get("/api/v1/health")
def health():
    return {"status": "ok"}
