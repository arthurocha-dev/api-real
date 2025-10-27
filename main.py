from fastapi import FastAPI 
from settings import Settings
from sqlalchemy import create_engine



app = FastAPI()


from app.api.miniongears import router 


db = create_engine(Settings.db_url) 


app.include_router(router)