from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas import LivroResponse, LivroCreate, LivroUpdate
from app.dependencies.dependencies import exigir_adm, parametros_paginacao
from sqlalchemy.orm import Session
from app.database import get_db
import app.services.livros as li

route = APIRouter(prefix="/livros", tags=["Livros"])


@route.post(
    "/",
    response_model=LivroResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(exigir_adm)]
)
def rota_criar_livro(dados: LivroCreate, db:Session = Depends(get_db)):
    try:
        return li.criar_livro(db, dados)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.get(
    "/",
    response_model= list[LivroResponse],
)
def rota_listar_livros(db:Session = Depends(get_db), pag: dict = Depends(parametros_paginacao), apenas_disponiveis: bool = False):
    try:
        return li.listar_livros(db, skip=pag["skip"], limit=pag["limit"], apenas_disponiveis= apenas_disponiveis)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )
        
@route.get(
    "/{livro_id}",
    response_model=LivroResponse,
)
def rota_buscar_livro(livro_id:int, db:Session = Depends(get_db)):
    try:
        return li.buscar_livro_por_id(db, livro_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )

@route.patch(
    "/{livro_id}",
    response_model=LivroResponse,
    dependencies=[Depends(exigir_adm)]
)
def rota_atualizar_livro(livro_id: int, dados: LivroUpdate, db:Session = Depends(get_db)):
    try:
        return li.atualizar_livro(db,livro_id,dados)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.post(
    "/{livro_id}/autores/{autor_id}",
    status_code=status.HTTP_201_CREATED,
    response_model= LivroResponse,
    dependencies=[Depends(exigir_adm)]
)
def rota_associar_autor_livro(livro_id:int, autor_id: int, db:Session = Depends(get_db)):
    try:
       return li.associar_autor_livro(db,livro_id,autor_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.delete(
    "/{livro_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    dependencies=[Depends(exigir_adm)]
)
def rota_deletar_livro(livro_id:int, db:Session = Depends(get_db)):
    try:
        return li.remover_livro(db,livro_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )