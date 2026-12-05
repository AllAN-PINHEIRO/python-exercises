from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.models import Leitor
from app.schemas import  LeitorCreate, LeitorUpdate





def criar_leitores(db:Session, dados:LeitorCreate) ->Leitor:
    leitor = Leitor(**dados.model_dump())
    db.add(leitor)
    try:
        db.commit()
        return leitor
    except IntegrityError:
        db.rollback()
        raise ValueError(f"email {dados.email} duplicado")

def listar_leitores(db:Session, skip: int = 0, limit: int = 10) -> list[Leitor]:
    query = select(Leitor).order_by(Leitor.nome).offset(skip).limit(limit)

    return list(db.scalars(query).all())

def buscar_leitor_por_id(db:Session, leitor_id:int) -> Leitor:
    leitor = db.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor de id {leitor_id} não encontrado")

    return leitor

def atualizar_leitor(db:Session,leitor_id:int, dados:LeitorUpdate) ->Leitor:
    leitor = buscar_leitor_por_id(db, leitor_id)
    atualizar = dados.model_dump(exclude_unset=True)

    for campo, valor in atualizar.items():
        setattr(leitor,campo,valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("Erro ao tentar atualizar o leitor")

    db.refresh(leitor)
    return leitor
