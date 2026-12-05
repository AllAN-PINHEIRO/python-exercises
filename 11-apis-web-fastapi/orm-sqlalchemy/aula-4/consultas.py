from sqlalchemy import select, func, desc
from sqlalchemy.orm import Session,selectinload,joinedload
from models import Livro, Leitor, Emprestimo, livro_autor, Autor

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


def livros_com_emprestimos(session: Session) -> list[Livro]:
    query = (
        select(Livro)
        .where(Livro.emprestimos.any()) 
        .options(selectinload(Livro.emprestimos)) # Já carrega os empréstimos em 1 query extra (evita N+1)
        .order_by(Livro.titulo)
    )
    return list(session.scalars(query).all())

def listar_emprestimo_do_leitor(session:Session, id_leitor: int) -> list[tuple]:  #(título do livro, emprestado_em, devolvido_em), usando joinedload no livro.
    query = select(Emprestimo).where(Emprestimo.leitor_id == id_leitor).options(joinedload(Emprestimo.livro))

    emprestimos = session.scalars(query).all()

    return [
        (emp.livro.titulo, emp.emprestado_em, emp.devolvido_em)
        for emp in emprestimos
    ]

def historico_do_livro(session: Session, livro_id: int) -> list[tuple]:
    query = (
        select(Emprestimo)
        .where(Emprestimo.livro_id == livro_id)
        .options(joinedload(Emprestimo.leitor))
        .order_by(Emprestimo.id)
    )
    historico = session.scalars(query).all()

    return [
        (his.leitor.nome, his.emprestado_em, his.devolvido_em)
        for his in historico
    ]

def livros_do_autor(session:Session, nome_autor: str) -> list[Livro]:
    query = select(Livro).where(Livro.autores.any(Autor.nome == nome_autor,)).order_by(Livro.id)

    livros = session.scalars(query).all()
    return list(livros)


def listar_autores(session:Session) -> list[Autor]:
    query = select(Autor).order_by(Autor.nome)
    autores = session.scalars(query).all()
    return list(autores)

def livros_com_autores(session:Session) ->list[Livro]:
    query = select(Livro).options(selectinload(Livro.autores)).order_by(Livro.titulo)
    lista = session.scalars(query).all()
    return list(lista)