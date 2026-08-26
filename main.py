## mainate of the project 
# fast api call a normal function deal with it using api

from fastapi import FastAPI 

from dotenv import load_dotenv # this gets also the . env content with hello world 
load_dotenv(".env") # must call before base to make it see the dotenv 

from routes import base 

app = FastAPI()
app.include_router(base.base_router)

