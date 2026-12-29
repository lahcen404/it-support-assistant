from fastapi import FastAPI

app = FastAPI(
    title="IT Support AI Assistant",
    version="1.0.0"
)


@app.get("/")
def root():
    return {"message": "IT Support AI Assistant is running"}