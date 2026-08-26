## mainate of the project 
# fast api call a normal function deal with it using api

from fastapi import FastAPI 

app = FastAPI()

@app.get("/welcome")  ## decorator uses to control the function "post/get" when i type /welcom on the url 
def welcome():
    return {
        "message": "hello world"  ## dict
    }
# uvicorn main:app --reload --host 0.0.0.0 --port 5000 allow all users but only with port 5000 to run on it 