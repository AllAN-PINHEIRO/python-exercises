from fastapi import APIRouter, HTTPException, status, Depends
from app.schemas import AutorResponse, AutorCreate
from app.dependencies.dependencies import exigir_adm, parametros_paginacao
from sqlalchemy.orm import Session
from app.database import get_db
from app.services.autores import criar_autor, listar_autor




route = APIRouter(prefix="/autores", tags=["Autores"])

@route.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=AutorResponse,
    dependencies=[Depends(exigir_adm)]
)
def rota_criar_autor(dados: AutorCreate,db: Session = Depends(get_db)):
    try:
        return criar_autor(db, dados)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro),
        )

@route.get(
    "/",
    response_model=list[AutorResponse],
    )
def rota_lista_autores(pag: dict = Depends(parametros_paginacao), db:Session=Depends(get_db)):
    try:
        return listar_autor(db, skip=pag["skip"], limit=pag["limit"])
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro),
        )



