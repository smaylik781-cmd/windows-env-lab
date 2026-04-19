from fastapi import FastAPI
import os

app = FastAPI(title="Windows Dev Lab")

@app.get("/")
def root():
    return {
        "message": "Windows dev environment works!",
        "user": "smayl",
        "os": os.name
    }

@app.get("/health")
def health():
    return {"status": "ok"}