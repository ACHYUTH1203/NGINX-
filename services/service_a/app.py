from fastapi import FastAPI

app = FastAPI(title="Service A")

@app.get("/")
def root():
    return {
        "service": "A",
        "message": "Hello from Service A"
    }

@app.get("/health")
def health():
    return {"status": "ok", "service": "A"}
