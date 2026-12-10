
from fastapi import FastAPI

app = FastAPI(title="My First FastAPI Project")

@app.get("/")
def home():
    return {"message": "FastAPI is running successfully!"}

@app.get("/health")
def health():
    return {"status": "healthy"}
