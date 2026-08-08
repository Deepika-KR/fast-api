from fastapi import FastAPI

app = FastAPI()
@app.get("/welcome")
def get_welcome():
    return {"message": "Welcome to the Fast API!"}

@app.get("/greet")
def get_greet():
    return {"message": "Hello World!"}
