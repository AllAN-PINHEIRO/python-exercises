from datetime import datetime

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from models import Emprestimo, Leitor, Livro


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
    emprestimo = Emprestimo(livro_id=livro_id, leitor_id=leitor_id)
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