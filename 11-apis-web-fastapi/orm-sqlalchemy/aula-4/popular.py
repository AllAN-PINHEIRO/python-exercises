# popular.py
from sqlalchemy.orm import Session
from database import SessionLocal, engine
from models import Base
from operacoes import (
    associar_autor,
    criar_autor,
    criar_leitor,
    criar_livro,
    emprestar_livro,
)

Base.metadata.create_all(engine)


def popular_autores_e_livros(session: Session) -> None:
    criar_livro(session=session, titulo="Antologia de Contos", copias_disponiveis=2)

    dados_autores = {
        "Machado de Assis": ["Dom Casmurro", "Memórias Póstumas", "Antologia de Contos"],
        "Aluísio Azevedo": ["O Cortiço"],
        "Graciliano Ramos": ["Vidas Secas", "Antologia de Contos"],
        "Jorge Amado": ["Capitães da Areia"],
        "José de Alencar": ["Iracema"],
    }

    for nome_autor, livros in dados_autores.items():
        criar_autor(session, nome_autor)
        for titulo_livro in livros:
            associar_autor(session, titulo_livro, nome_autor)


with SessionLocal() as session:
    livro1 = criar_livro(session=session, titulo="Dom Casmurro", copias_disponiveis=3)
    livro2 = criar_livro(session=session, titulo="Memórias Póstumas", copias_disponiveis=2)
    livro3 = criar_livro(session=session, titulo="O Cortiço", copias_disponiveis=1)
    livro4 = criar_livro(session=session, titulo="Vidas Secas", copias_disponiveis=4)
    livro5 = criar_livro(session=session, titulo="Capitães da Areia", copias_disponiveis=2)
    livro6 = criar_livro(session=session, titulo="Iracema", copias_disponiveis=1)

    leitor1 = criar_leitor(session=session, nome="Ana", email="ana@x.com")
    leitor2 = criar_leitor(session=session, nome="Bruno", email="bruno@x.com")
    leitor3 = criar_leitor(session=session, nome="Carla", email="Carla@x.com")
    leitor4 = criar_leitor(session=session, nome="Diego", email="Diego@x.com")

    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor1.id)
    emprestar_livro(session=session, livro_id=livro3.id, leitor_id=leitor1.id)
    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor2.id)
    emprestar_livro(session=session, livro_id=livro4.id, leitor_id=leitor2.id)
    emprestar_livro(session=session, livro_id=livro1.id, leitor_id=leitor3.id)
    emprestar_livro(session=session, livro_id=livro6.id, leitor_id=leitor3.id)
    emprestar_livro(session=session, livro_id=livro2.id, leitor_id=leitor4.id)
    emprestar_livro(session=session, livro_id=livro4.id, leitor_id=leitor4.id)

    popular_autores_e_livros(session)

print("Banco populado com sucesso!")