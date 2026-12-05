from datetime import datetime
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session, selectinload
from app.models import Autor, Leitor, Emprestimo,Livro
from app.schemas import AutorCreate, LeitorCreate, LeitorUpdate, LivroCreate, LivroUpdate


def criar_autor(db: Session, dados: AutorCreate) -> Autor:
    autor = Autor(nome = dados.nome)
    db.add(autor)
    try:
        db.commit()  
        return autor
    except Exception:
        db.rollback()
        raise ValueError("autor já cadastrado")


def listar_autores(db: Session, skip: int = 0, limit:int = 10 ) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome).offset(skip).limit(limit)

    return (list(db.scalars(query).all))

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

def atualizar_livro(db:Session, livro_id, dados: LivroUpdate) -> Livro:
    livro = buscar_livro_por_id(db,livro_id)
    atualizar = dados.model_dump(exclude_unset=True)