from fastapi import FastAPI

app = FastAPI(title="ReleaseOps API")

VERSION = "0.1.0"


@app.get("/")
def home():
    return {"message": "Welcome to ReleaseOps API"}


@app.get("/health")
def health():
    return {"status": "UP"}


@app.get("/version")
def version():
    return {"version": VERSION}

# Inventory API
@app.get("/inventory")
def inventory():
    return {
        "items": [
            {"id": 1, "name": "Laptop", "quantity": 10},
            {"id": 2, "name": "Monitor", "quantity": 20},
            {"id": 3, "name": "Keyboard", "quantity": 15}
        ]
    }