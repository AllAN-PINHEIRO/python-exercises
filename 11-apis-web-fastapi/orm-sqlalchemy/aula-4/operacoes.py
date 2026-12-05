from datetime import datetime

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro, Autor


def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if copias_disponiveis < 1:
        raise ValueError("É necessário pelo menos uma cópia")

    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise ValueError(f"Título já cadastrado: {titulo}")
    return livro


def criar_leitor(session: Session, nome: str, email: str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback() #faltou os parentes do rollback
        raise ValueError(f"E-mail já cadastrado: {email}")
    return leitor


def emprestar_livro(session: Session, livro_id: int, leitor_id: int) -> Emprestimo:
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)
    if leitor is None:
        raise ValueError(f"leitor {leitor_id} não existe")
    if livro is None:
        raise ValueError(f"Livro {livro_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"Livro {livro_id} sem cópias disponíveis")
    

    livro.copias_disponiveis -= 1
    emprestimo = Emprestimo(livro=livro, leitor=leitor)
    session.add(emprestimo)
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise
    return emprestimo


def devolver_livro(session: Session, emprestimo_id: int) -> None:
    emprestimo = session.get(Emprestimo, emprestimo_id)
    if emprestimo is None:
        raise ValueError(f"Empréstimo {emprestimo_id} não encontrado")

    livro = session.get(Livro, emprestimo.livro_id)
    if emprestimo.devolvido_em is not None: #estava faltando a verificação se o campo de devolução já estava preenchido para aquela operação, então adicinei a verificação
        raise ValueError(f"devolução já efetuada")
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1
    try:
        session.commit()
    except Exception:
        session.rollback()
        raise

def remover_livro(session: Session, livro_id: int) -> None:
    livro = session.get(Livro, livro_id)
    if livro is None:
        raise ValueError(f"O livro {livro_id} não existe nos cadastrados.")

    emprestimo_existente = session.scalars(
        select(Emprestimo).where(Emprestimo.livro_id == livro_id)
    ).first()

    if emprestimo_existente is not None:
        raise ValueError("Esse livro já teve empréstimos e não pode ser removido.")

    try:
        session.delete(livro)
        session.commit()
    except Exception:
        session.rollback()
        raise


def criar_autor(session: Session, nome: str) -> Autor:
    autor = Autor(nome=nome)
    session.add(autor)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise
    return autor


def associar_autor(session: Session, titulo_livro: str, nome_autor: str) -> None:
    livro = session.execute(
        select(Livro).where(Livro.titulo == titulo_livro)
    ).scalar_one_or_none()

    autor = session.execute(
        select(Autor).where(Autor.nome == nome_autor)
    ).scalar_one_or_none()

    if livro is None or autor is None:
        raise ValueError("Autor ou livro inexistente")

    if autor not in livro.autores:
        livro.autores.append(autor)
        try:
            session.commit()
        except IntegrityError:
            session.rollback()
            raise