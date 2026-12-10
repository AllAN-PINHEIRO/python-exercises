from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas import EmprestimoResponse, EmprestimoCreate
from app.dependencies.dependencies import obter_usuario_logado, exigir_adm, parametros_paginacao
from sqlalchemy.orm import Session
from app.database import get_db
import app.services.emprestimos as emp

route = APIRouter(prefix="/emprestimos", tags=["Emprestimos"])


@route.post(
    "/{livro_id}/leitor/{leitor_id}",
    response_model= EmprestimoResponse,
    status_code=status.HTTP_201_CREATED,
    dependencies=[Depends(obter_usuario_logado)]
)
def rota_emprestar_livro(livro_id:int, leitor_id:int, db: Session = Depends(get_db)):
    try:
        return emp.emprestar_livro(db, livro_id, leitor_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

@route.patch(
    "/{emprestimo_id}",
    response_model=EmprestimoResponse,
    dependencies=[Depends(obter_usuario_logado)]
)
def rota_devolver_livro(emprestimo_id: int, db: Session = Depends(get_db)):
    try:
        return emp.devolver_livro(db, emprestimo_id)
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(erro)
        )



@route.get(
    "/",
    response_model= list[EmprestimoResponse],
    dependencies=[Depends(exigir_adm)]
    )
def rota_listar_emprestimos(pag: dict = Depends(parametros_paginacao), apenas_ativos: bool = False, db: Session = Depends(get_db)):
    try:
        return emp.listar_emprestimo(db, apenas_ativos=apenas_ativos, skip=pag["skip"], limit=pag["limit"])
    except ValueError as erro:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(erro)
        )

    