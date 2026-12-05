from sqlalchemy.orm import Session
from models import Livro, Leitor, Emprestimo
from datetime import datetime
from sqlalchemy.exc import IntegrityError

def criar_livro(session: Session, titulo: str, copias_disponiveis: int) -> Livro:
    if  copias_disponiveis <1 :
        raise ValueError("é necessário pelo menos uma copia")
    
    livro = Livro(titulo=titulo, copias_disponiveis=copias_disponiveis)
    session.add(livro)
    try:
        session.commit()
        return livro
    except IntegrityError:
        session.rollback()
        raise ValueError(f"titulo {titulo} já existente")
    

def criar_leitor(session: Session, nome:str, email:str) -> Leitor:
    leitor = Leitor(nome=nome, email=email)
    session.add(leitor)
    try:
        session.commit()
        return leitor
    except IntegrityError:
        session.rollback()
        raise ValueError(f"email {email} já cadastrado")
    

def emprestar_livro(session:Session, livro_id: int, leitor_id:int) -> Emprestimo:
   
    livro = session.get(Livro, livro_id)
    leitor = session.get(Leitor, leitor_id)

    if livro is None:
        raise ValueError(f"Livro {livro_id}não encontrado")
    if leitor is None:
        raise ValueError(f"Leitor {leitor_id} não encontrado")
    if livro.copias_disponiveis < 1:
        raise ValueError(f"O livro {livro_id} não tem copias disponíveis")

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
        raise ValueError(f"emprestimo {emprestimo_id} não existe")
    if emprestimo.devolvido_em is not None:
        raise ValueError(f"emprestimo {emprestimo_id} já devolvido")

    livro = session.get(Livro, emprestimo.livro_id)
    emprestimo.devolvido_em = datetime.now()
    livro.copias_disponiveis += 1

    try:
        session.commit()
    except Exception:
        session.rollback()
        raise



