from pydantic import BaseModel, Field, EmailStr

class TesteRequest(BaseModel):
    name: str = Field(...,
         title="Nome do usuário tititulo",
        description="descricao usuario",
        min_length=3,
        max_length=40,
    )
    # email: EmailStr = Field(..., description="E-mail válido")

class TesteResponse(BaseModel):
    mensager: str = Field(example="Usuario criado")