from fastapi import FastAPI, Request
import json
import os

app = FastAPI()

@app.get("/")
async def root():
    return {
        "message": "Ejemplo hola emerson"
        "You can use this API to manage your notes."
    }