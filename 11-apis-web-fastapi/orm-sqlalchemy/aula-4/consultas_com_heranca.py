from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.orm import Session, joinedload,selectinload

from database import SessionLocal
from models import Autor, Emprestimo, Leitor, Livro


def listar_emprestimos_detalhe(session: Session) -> list[tuple]:
    query = select(Emprestimo).options(
        joinedload(Emprestimo.livro),
        joinedload(Emprestimo.leitor))
    lista = session.scalars(query).all()
                                                            
    return [
        (lis.livro.titulo, lis.leitor.nome, lis.devolvido_em) for lis in lista 
    ]


def livros_para_relatorio(session: Session) -> list[Livro]:
    query = (
        select(Livro)
        .options(selectinload(Livro.emprestimos))
        .order_by(Livro.titulo)
    )
    return list(session.scalars(query).all())

def adicionar_autor(session: Session, livro_id: int, autor_id: int) -> None:
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise ValueError(f"O livro de id {livro_id} não encontrado")

    autor = session.get(Autor, autor_id)
    if autor is None:
        raise ValueError(f"autor de id {autor_id} não encontrado")

    if autor in livro.autores:
        raise ValueError("autor ja assosciado")
    livro.autores.append(autor)

    try:
        session.commit()
    except Exception:
        session.rollback()
        raise 



def livros_do_autor(session: Session, nome: str) -> list[Livro]:
    query = (
        select(Livro).where(Livro.autores.any(Autor.nome == nome)).options(selectinload(Livro.autores)).order_by(Livro.titulo)
    )
    livros = list(session.scalars(query).all())
    return livros


def remover_leitor(session: Session, leitor_id: int) -> None:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"Leitor {leitor_id} não existe")

    tem_emprestimo = session.scalar(
        select(Emprestimo.id).where(Emprestimo.leitor_id == leitor_id).limit(1)
    )
    if tem_emprestimo is not None:
        raise ValueError(
            f"Não é possível excluir '{leitor.nome}': leitor possui empréstimos registrados"
        )

    session.delete(leitor)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def total_emprestimos_do_leitor(session: Session, leitor_id: int) -> int:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f" leitor {leitor_id} não encontrado")
    query = select(func.count(Emprestimo.id)).where(Emprestimo.leitor_id == leitor_id)
    return session.scalar(query) or 0


def devolver_todos_do_leitor(session: Session, leitor_id: int) -> None:
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} inexistente")
    for emp in leitor.emprestimos:
        if emp.devolvido_em is None:
            emp.devolvido_em = datetime.now()
            emp.livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def listar_autores(session:Session) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome)
    autores = session.scalars(query).all()
    return list(autores)


def listar_leitores(session:Session) -> list[Leitor]:
    return session.scalars(select(Leitor)).all()


if __name__=="__main__":
    with SessionLocal() as session:
        #print(listar_emprestimos_detalhe(session))
        #print(livros_para_relatorio(session))
        #print(adicionar_autor(session,1,3))
        #print(livros_do_autor(session, "Machado de Assis"))
        #print(listar_leitores(session))
        #print(remover_leitor(session, 3))
        #print(listar_leitores(session))
        #print(total_emprestimos_do_leitor(session, 1))
        print(livros_para_relatorio(session))
        devolver_todos_do_leitor(session, 2)
        #print(listar_emprestimos_detalhe(session))

      
