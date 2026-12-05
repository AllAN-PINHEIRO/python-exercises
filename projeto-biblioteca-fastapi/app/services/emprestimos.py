from datetime import datetime
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models import Emprestimo,Livro
from app.services.leitores import  buscar_leitor_por_id
from app.services.livros import buscar_livro_por_id



def emprestar_livro(db:Session, livro_id:int, leitor_id:int) ->Emprestimo:
    leitor = buscar_leitor_por_id(db,leitor_id)
    livro = buscar_livro_por_id(db, livro_id)

    if livro.copias_disponiveis == 0:
        raise ValueError(f"o livro {livro.titulo} não está disponivel")

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro_id=livro_id, leitor_id=leitor_id)

    db.add(emprestimo)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("erro ao tentar salvar o emprestimo")
    db.refresh(emprestimo)
    return emprestimo

def devolver_livro(db:Session, emprestimo_id:int) -> Emprestimo:
    emprestimo = db.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError("emprestimo não encontrado")
    if emprestimo.devolvido_em is not None:
        raise ValueError("emprestimo já realizado")

    livro = db.get(Livro, emprestimo.livro_id)
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("erro ao tentar salvar a devolução")

    db.refresh(emprestimo)
    return emprestimo

def listar_emprestimo(db:Session, apenas_ativos: bool = False, skip:int =0, limit:int = 10) -> list[Emprestimo]:
    query = select(Emprestimo).order_by(Emprestimo.id.desc()).offset(skip).limit(limit)
    if apenas_ativos:
        query = query.where(Emprestimo.devolvido_em.is_(None))

    return list(db.scalars(query).all())
    