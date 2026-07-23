from fastapi import FastAPI

app = FastAPI(
    title='TeachFlow AI',
    version='1.0.0'
)

@app.get("/")
def root():
    return {
        "message": "TeachFlow AI running!"
    }