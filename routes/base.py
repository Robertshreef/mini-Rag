# every set of routes of special task will have a specific file
#   so will created the bsae route 
# have route of (/)  default route 
import os 
from fastapi import FastAPI,APIRouter 


base_router = APIRouter(
    prefix="/api/v1" ,
    tags=["api_v1"] ,
)


@base_router.get("/") ## decorator uses to control the function "post/get" when i type /welcom on the url 
async def welcome(): # def waits and blocks until the task is done; async def pauses with await to handle other requests while waiting.
    app_name = os.getenv('APP_NAME')
    app_version=os.getenv('APP_VERSION')
    return {
       "app_name" : app_name ,
       "app_version":app_version
    }
 