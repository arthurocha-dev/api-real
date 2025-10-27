from sqlalchemy.orm import DeclarativeBase
from typing import Final
from advanced_alchemy.base import orm_registry


#faz com que todos que compartilharem dessa mesma variavel, seja inclusas nos registros da tabela
METADATA: Final = orm_registry.metadata
DeclarativeBase.metadata = METADATA

class BaseClass(DeclarativeBase):
    pass

