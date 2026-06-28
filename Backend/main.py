from fastapi import FastAPI

app = FastAPI(
    title="AI Career Copilot API"
)

@app.get("/")
def home():
    return {
        "message": "AI Career Copilot API Running"
    }