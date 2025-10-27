import sqlalchemy as tp
from datetime import datetime
from typing import Final
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import BaseClass




class Users(BaseClass):
    __tablename__ =  "users"

    id: Mapped[int] = mapped_column(tp.Integer, primary_key=True, autoincrement=True)
    user: Mapped[str] = mapped_column(tp.String, nullable=False, unique=True )
    password: Mapped[str] = mapped_column(tp.String, nullable=False)
    empresa: Mapped[str] = mapped_column(tp.String, nullable=False)
    data_create: Mapped[datetime] = mapped_column(tp.DateTime, nullable=False)
    adm: Mapped[int] = mapped_column(tp.Integer, nullable= False)

