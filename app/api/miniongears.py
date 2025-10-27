from fastapi import APIRouter
import typing
from app.schemas.user import TesteRequest, TesteResponse
from app.enums.tags import ApiTag



router: typing.Final = APIRouter(prefix= "/ongears",tags= [ApiTag.MINIONGEARS])


@router.post("/teste",response_model=TesteResponse)
async def testeController(user: TesteRequest):
    return {"mensager": f"{user.name} criado!"}