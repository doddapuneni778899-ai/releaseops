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