from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.models import Autor, Emprestimo,Livro
from app.schemas import LivroCreate, LivroUpdate




def criar_livro(db: Session, dados: LivroCreate) -> Livro:
    livro = Livro(**dados.model_dump())
    db.add(livro)

    try:
        db.commit()
        return livro
    except IntegrityError:
        db.rollback()
        raise ValueError("livro já cadastrado")

def listar_livros(db:Session, skip: int = 0, limit:int = 10, apenas_disponiveis : bool = False) -> list[Livro]:
    query = select(Livro).options(selectinload(Livro.autores)).order_by(Livro.titulo).offset(skip).limit(limit)

    if apenas_disponiveis:
       query =  query.where(Livro.copias_disponiveis >0)

    return list(db.scalars(query).all())

def buscar_livro_por_id(db: Session, livro_id: int) -> Livro:
    query = select(Livro).where(Livro.id == livro_id).options(selectinload(Livro.autores))

    livro = db.scalar(query)

    if livro is None:
        raise ValueError(f"id do livro {livro_id} não encontrado")

    return livro 

def atualizar_livro(db:Session, livro_id:int, dados: LivroUpdate) -> Livro:
    livro = buscar_livro_por_id(db,livro_id)
    atualizar = dados.model_dump(exclude_unset=True)
    for campo,valor in atualizar.items():
        setattr(livro,campo,valor)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError(f"erro ao tentar atualizar o livro")

    db.refresh(livro)
    return livro


def associar_autor_livro(db:Session, livro_id:int, autor_id:int) ->Livro:
    livro = buscar_livro_por_id(db, livro_id)
    if livro is None:
        raise ValueError(f"livro de id {livro_id} não encontrado")
    
    autor = db.get(Autor, autor_id)
    if autor is None:
        raise ValueError(f"autor de id {autor_id} não encontrado")

    if autor in livro.autores:
        raise ValueError(f"o autor de id {autor_id} já está associado ao livro")

    livro.autores.append(autor)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("erro ao salvar associação")

    db.refresh(livro)
    return livro

def remover_livro(db: Session, livro_id:int) ->None:
    livro = buscar_livro_por_id(db, livro_id)
    query = db.scalar(select(Emprestimo).where(Emprestimo.livro_id == livro_id).limit(1))
    if query is not None:
        raise ValueError("a remoção do livro não é possíve, pois a emprestimos vinculados a este livro")

    db.delete(livro)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise ValueError("erro ao remover livro")
