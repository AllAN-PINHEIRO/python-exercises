from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session
from models import Livro, Leitor, Emprestimo

def listar_livros_disponiveis(session:Session) -> list[Livro]:

    query = select(Livro).where(Livro.copias_disponiveis >0).order_by(Livro.titulo)
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_livros_por_titulo(session: Session, trecho: str) -> list[Livro]:

    query = select(Livro).where(Livro.titulo.ilike(f"%{trecho}%"))
    resultado = session.scalars(query)
    livros = resultado.all()

    return list(livros)

def buscar_leitor_por_email(session:Session, email: str) -> Leitor | None:

    query = select(Leitor).where(Leitor.email == email)
    resultado = session.scalars(query)
    leitor_email = resultado.one_or_none()

    return leitor_email

def listar_livros_pagina(session: Session, pagina: int, tamanho: int) -> list[Livro]:
    if pagina <= 0:
        raise ValueError(f"pagina {pagina} não valida")
    if tamanho <= 0:
        raise ValueError(f"tamanho {tamanho} é invalido")

    pular = (pagina - 1) * tamanho

    query = (
        select(Livro)
        .order_by(Livro.titulo)
        .limit(tamanho)
        .offset(pular)
    )
    return list(session.scalars(query).all())




def contar_emprestimos_ativos(session:Session) -> int:
    query = select(func.count(Emprestimo.id)).where(Emprestimo.devolvido_em.is_(None))
    resultado = session.scalar(query)

    return resultado or 0

def listar_emprestimos_ativos(session:Session) -> list[tuple]: #(título, nome do leitor, data do empréstimo) com join, ordenado por título e depois por nome.
    query = (select (Livro.titulo, Leitor.nome, Emprestimo.emprestado_em)
             .select_from(Emprestimo)
             .join(Livro, Emprestimo.livro_id == Livro.id)
             .join(Leitor, Emprestimo.leitor_id == Leitor.id)
             .where(Emprestimo.devolvido_em==None)
             .order_by(Livro.titulo, Leitor.nome))

    return session.execute(query).all()

def emprestimos_por_livro(session:Session) -> list[tuple[str, int]]: #(título, total de empréstimos), incluindo livros sem nenhum empréstimo (total 0), ordenado por total decrescente e depois por título.

    total_emprestimos = func.count(Emprestimo.id).label("total")

    query = (select(Livro.titulo, total_emprestimos)
             .outerjoin(Emprestimo, Livro.id == Emprestimo.livro_id)
             .group_by(Livro.id, Livro.titulo)
             .order_by(desc(total_emprestimos), Livro.titulo)
             )

    return session.execute(query).all()