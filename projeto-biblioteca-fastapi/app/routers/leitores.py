from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas import LeitorResponse, LeitorCreate, LeitorUpdate
from app.dependencies.dependencies import exigir_adm, parametros_paginacao
from sqlalchemy.orm import Session
from app.database import get_db
import app.services.leitores as le



route = APIRouter(prefix="/leitores", tags=["Leitores"])


@route.post(
    "/",
    response_model=LeitorResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(exigir_adm)]
)
def rota_criar_leitor(dados:LeitorCreate, db:Session = Depends(get_db)):
    try:
        return le.criar_leitores(db, dados)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.get(
    "/",
    response_model=list[LeitorResponse]
)
def rota_listar_leitores(pag: dict = Depends (parametros_paginacao) ,db:Session = Depends(get_db)):
    try:
        return le.listar_leitores(db, skip= pag["skip"], limit= pag["limit"])
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.get(
    "/{leitor_id}",
    response_model=LeitorResponse
)
def rota_buscar_leitor_por_id(leitor_id:int, db:Session = Depends(get_db)):
    try:
        return le.buscar_leitor_por_id(db,leitor_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )

@route.patch(
    "/{leitor_id}",
    response_model=LeitorResponse,
    dependencies=[Depends(exigir_adm)]
)
def rota_atualizar_leitor(leitor_id:int, dados: LeitorUpdate, db:Session= Depends(get_db)):
    try:
        return le.atualizar_leitor(db,leitor_id, dados)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )
    
    
