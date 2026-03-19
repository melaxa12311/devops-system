from fastapi import FastAPI
import time

app = FastAPI()

@app.get("/")
def home():
    return {"status": "running"}

@app.get("/load")
def load():
    data = [i**2 for i in range(10000000)]
    return {"message": "High CPU load triggered"}

@app.get("/crash")
def crash():
    while True:
        pass