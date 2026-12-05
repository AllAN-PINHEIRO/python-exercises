from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from app.models import Autor
from app.schemas import AutorCreate


def criar_autor(db: Session, dados: AutorCreate) -> Autor:
    autor = Autor(nome = dados.nome)
    db.add(autor)
    try:
        db.commit()  
        return autor
    except IntegrityError:
        db.rollback()
        raise ValueError("autor já cadastrado")
    except Exception:
        db.rollback()
        raise


def listar_autor(db: Session, skip: int = 0, limit:int = 10 ) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome).offset(skip).limit(limit)

    return (list(db.scalars(query).all()))