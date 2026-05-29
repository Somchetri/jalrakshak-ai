from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "message": "JalRakshak AI Backend Running"
    }
