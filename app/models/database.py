from sqlalchemy import create_engine
from app.models.base import METADATA

def init_db(url: str):
    engine = create_engine(url, echo=True, future=True)
    METADATA.create_all(engine)
    return engine